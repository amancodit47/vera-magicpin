"""Stateful context store for the Vera message engine."""

import json
from datetime import datetime
from typing import Dict, Any, Optional, List
import uuid

class ContextStore:
    """In-memory context store with version tracking and ACK management."""
    
    def __init__(self):
        # Storage: {scope}:{context_id} -> {version, payload, stored_at}
        self.contexts: Dict[str, Dict[str, Any]] = {}
        self.ack_store: Dict[str, Dict[str, Any]] = {}
        self.conversation_history: Dict[str, List[Dict]] = {}
        self.start_time = datetime.utcnow()
    
    def store_context(self, scope: str, context_id: str, version: int, 
                      payload: Dict[str, Any], delivered_at: str) -> Dict[str, Any]:
        """Store a context with version tracking (idempotent by scope+version)."""
        
        key = f"{scope}:{context_id}"
        
        # Check if same version already stored (idempotent)
        if key in self.contexts:
            existing_version = self.contexts[key].get("version", 0)
            if existing_version >= version:
                # Return existing ACK
                return {
                    "accepted": True,
                    "ack_id": self.contexts[key].get("ack_id"),
                    "stored_at": self.contexts[key].get("stored_at"),
                    "reason": "already_stored"
                }
        
        # New or higher version - store it
        ack_id = f"ack_{uuid.uuid4().hex[:12]}"
        now = datetime.utcnow().isoformat() + "Z"
        
        self.contexts[key] = {
            "scope": scope,
            "context_id": context_id,
            "version": version,
            "payload": payload,
            "delivered_at": delivered_at,
            "stored_at": now,
            "ack_id": ack_id
        }
        
        return {
            "accepted": True,
            "ack_id": ack_id,
            "stored_at": now
        }
    
    def get_context(self, scope: str, context_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve stored context by scope and ID."""
        key = f"{scope}:{context_id}"
        ctx = self.contexts.get(key)
        return ctx["payload"] if ctx else None
    
    def get_all_contexts(self, scope: str) -> Dict[str, Any]:
        """Get all contexts for a specific scope."""
        result = {}
        for key, ctx in self.contexts.items():
            if key.startswith(f"{scope}:"):
                context_id = ctx["context_id"]
                result[context_id] = ctx["payload"]
        return result
    
    def get_health(self) -> Dict[str, Any]:
        """Get health status and context counts."""
        uptime = (datetime.utcnow() - self.start_time).total_seconds()
        
        contexts_loaded = {
            "category": len([k for k in self.contexts.keys() if k.startswith("category:")]),
            "merchant": len([k for k in self.contexts.keys() if k.startswith("merchant:")]),
            "customer": len([k for k in self.contexts.keys() if k.startswith("customer:")]),
            "trigger": len([k for k in self.contexts.keys() if k.startswith("trigger:")])
        }
        
        return {
            "status": "ok",
            "uptime_seconds": int(uptime),
            "contexts_loaded": contexts_loaded
        }
    
    def add_conversation_history(self, merchant_id: str, msg_id: str, 
                                 msg_data: Dict[str, Any]):
        """Track sent messages for context in next composition."""
        if merchant_id not in self.conversation_history:
            self.conversation_history[merchant_id] = []
        self.conversation_history[merchant_id].append({
            "msg_id": msg_id,
            **msg_data
        })
    
    def get_conversation_history(self, merchant_id: str, limit: int = 5) -> List[Dict]:
        """Get recent conversation history for a merchant."""
        history = self.conversation_history.get(merchant_id, [])
        return history[-limit:]


# Singleton instance
_store = ContextStore()

def get_context_store() -> ContextStore:
    return _store
