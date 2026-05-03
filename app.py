"""Flask API server for Vera message engine."""

import os
import json
import logging
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS

from vera.context_store import get_context_store
from vera.composer import compose

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Global context store
store = get_context_store()

# Configuration
TEAM_INFO = {
    "team_name": "MagicPin Vera Team",
    "team_members": ["Engineer"],
    "model": "deterministic-composer-v1",
    "approach": "Decision-tree based composer with trigger-type routing + category-specific voice rules + merchant context personalization",
    "contact_email": "vera@magicpin.com",
    "version": "1.0.0"
}

MAX_ACTIONS_PER_TICK = 20
MAX_PAYLOAD_SIZE = 500 * 1024  # 500 KB
MAX_TIMEOUT = 30


# ============================================================================
# Health & Metadata Endpoints
# ============================================================================

@app.route('/v1/healthz', methods=['GET'])
def healthz():
    """Health check endpoint."""
    health = store.get_health()
    return jsonify(health), 200


@app.route('/v1/metadata', methods=['GET'])
def metadata():
    """Bot metadata endpoint."""
    return jsonify(TEAM_INFO), 200


# ============================================================================
# Context Management Endpoints
# ============================================================================

@app.route('/v1/context', methods=['POST'])
def store_context():
    """
    Store context (category, merchant, customer, trigger).
    Idempotent by scope + version.
    
    Request body:
    {
        "scope": "merchant|customer|category|trigger",
        "context_id": "m_001_...",
        "version": 3,
        "payload": {...},
        "delivered_at": "2026-04-29T10:00:00Z"
    }
    """
    try:
        data = request.get_json()
        
        # Validation
        required = ["scope", "context_id", "version", "payload", "delivered_at"]
        if not all(k in data for k in required):
            return jsonify({"error": "Missing required fields"}), 400
        
        # Check payload size
        payload_size = len(json.dumps(data["payload"]))
        if payload_size > MAX_PAYLOAD_SIZE:
            return jsonify({
                "error": f"Payload exceeds {MAX_PAYLOAD_SIZE} bytes"
            }), 413
        
        # Store in context store
        result = store.store_context(
            scope=data["scope"],
            context_id=data["context_id"],
            version=data["version"],
            payload=data["payload"],
            delivered_at=data["delivered_at"]
        )
        
        logger.info(f"Stored context: {data['scope']}:{data['context_id']} v{data['version']}")
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error storing context: {e}")
        return jsonify({"error": str(e)}), 500


# ============================================================================
# Tick Processing
# ============================================================================

@app.route('/v1/tick', methods=['POST'])
def tick():
    """
    Process tick: compose messages for active triggers.
    
    Request body:
    {
        "window_id": "tick_2026_W17_005",
        "actions": [
            {
                "action_id": "act_001",
                "scope": "merchant|customer",
                "trigger_id": "trg_001_...",
                "merchant_id": "m_001_...",
                "customer_id": "c_001_..." (optional)
            }
        ]
    }
    """
    try:
        data = request.get_json()
        actions = data.get("actions", [])
        
        # Enforce action cap per tick
        if len(actions) > MAX_ACTIONS_PER_TICK:
            return jsonify({
                "error": f"Too many actions ({len(actions)}) — max {MAX_ACTIONS_PER_TICK} per tick"
            }), 429
        
        replies = []
        
        for action in actions:
            action_id = action.get("action_id")
            merchant_id = action.get("merchant_id")
            trigger_id = action.get("trigger_id")
            customer_id = action.get("customer_id")
            
            try:
                # Retrieve context
                category_ctx = store.get_context("category", 
                                                action.get("category_id", ""))
                merchant_ctx = store.get_context("merchant", merchant_id)
                trigger_ctx = store.get_context("trigger", trigger_id)
                customer_ctx = store.get_context("customer", customer_id) if customer_id else None
                
                if not merchant_ctx or not trigger_ctx:
                    replies.append({
                        "action_id": action_id,
                        "success": False,
                        "reason": "missing_context"
                    })
                    continue
                
                # Determine category from merchant
                category = merchant_ctx.get("identity", {}).get("category_slug", "")
                
                # Compose message
                result = compose(
                    category=category,
                    merchant=merchant_ctx,
                    trigger=trigger_ctx,
                    customer=customer_ctx
                )
                
                # Store in conversation history
                msg_id = f"msg_{action_id}"
                store.add_conversation_history(merchant_id, msg_id, {
                    "timestamp": datetime.utcnow().isoformat() + "Z",
                    "message": result["message"],
                    "cta": result["cta"],
                    "send_as": result["send_as"]
                })
                
                replies.append({
                    "action_id": action_id,
                    "success": True,
                    "message_id": msg_id,
                    "composition": result
                })
                
                logger.info(f"Composed message for {merchant_id}: {action_id}")
                
            except Exception as e:
                logger.error(f"Error composing for action {action_id}: {e}")
                replies.append({
                    "action_id": action_id,
                    "success": False,
                    "error": str(e)
                })
        
        return jsonify({
            "window_id": data.get("window_id"),
            "tick_timestamp": datetime.utcnow().isoformat() + "Z",
            "total_actions": len(actions),
            "successful_compositions": len([r for r in replies if r.get("success")]),
            "replies": replies
        }), 200
        
    except Exception as e:
        logger.error(f"Error processing tick: {e}")
        return jsonify({"error": str(e)}), 500


# ============================================================================
# Reply Handling (Replay Test Scenarios)
# ============================================================================

@app.route('/v1/reply', methods=['POST'])
def handle_reply():
    """
    Handle merchant/customer reply and determine next action.
    
    Request body:
    {
        "message_id": "msg_001",
        "merchant_id": "m_001_...",
        "customer_id": "c_001_..." (optional),
        "reply_text": "Yes please",
        "reply_timestamp": "2026-04-29T10:05:00Z"
    }
    """
    try:
        data = request.get_json()
        
        message_id = data.get("message_id")
        merchant_id = data.get("merchant_id")
        reply_text = data.get("reply_text", "").lower()
        
        # Get merchant context for history
        merchant_ctx = store.get_context("merchant", merchant_id)
        if not merchant_ctx:
            return jsonify({"error": "Merchant not found"}), 404
        
        # Simple intent detection for replies
        intent = "unclear"
        next_action = None
        
        if any(word in reply_text for word in ["yes", "ok", "sure", "1", "2", "confirm", "book"]):
            intent = "positive_engagement"
            next_action = "confirm_booking" if "book" in reply_text else "proceed"
        elif any(word in reply_text for word in ["no", "later", "not now", "skip"]):
            intent = "postpone"
            next_action = "respect_timing"
        elif any(word in reply_text for word in ["thank", "thanks", "tq"]):
            intent = "gratitude"
            next_action = "close_conversation"
        elif any(word in reply_text for word in ["why", "how", "what", "?"]):
            intent = "clarification_needed"
            next_action = "provide_details"
        elif reply_text.startswith("auto-reply") or "message" in reply_text.lower():
            intent = "likely_auto_reply"
            next_action = "skip_auto_reply"
        
        # Store reply in history
        store.add_conversation_history(merchant_id, message_id, {
            "timestamp": data.get("reply_timestamp"),
            "reply_text": reply_text,
            "intent": intent
        })
        
        return jsonify({
            "message_id": message_id,
            "merchant_id": merchant_id,
            "intent_detected": intent,
            "next_action": next_action,
            "processed_at": datetime.utcnow().isoformat() + "Z"
        }), 200
        
    except Exception as e:
        logger.error(f"Error handling reply: {e}")
        return jsonify({"error": str(e)}), 500


# ============================================================================
# Error Handlers
# ============================================================================

@app.route('/', methods=['GET'])
def root():
    """Root endpoint with basic service info."""
    return jsonify({
        "service": "Vera Message Engine",
        "status": "running",
        "endpoints": [
            "/v1/healthz",
            "/v1/metadata",
            "/v1/context",
            "/v1/tick",
            "/v1/reply"
        ],
        "message": "Use /v1/healthz or /v1/metadata for API checks."
    }), 200


@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(e):
    logger.error(f"Internal server error: {e}")
    return jsonify({"error": "Internal server error"}), 500


# ============================================================================
# Main
# ============================================================================

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("DEBUG", "False") == "True"
    app.run(host="0.0.0.0", port=port, debug=debug)
