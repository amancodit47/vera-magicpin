#!/usr/bin/env python3
"""
Local test harness for Vera message engine.
Tests all API endpoints and validates response format.
"""

import json
import requests
import sys
from datetime import datetime, timedelta

BASE_URL = "http://localhost:5000"
VERBOSE = "--verbose" in sys.argv

def log(msg, level="INFO"):
    """Log with timestamp."""
    ts = datetime.now().strftime("%H:%M:%S")
    print(f"[{ts}] {level}: {msg}")

def test_healthz():
    """Test GET /v1/healthz"""
    log("Testing /v1/healthz...")
    try:
        resp = requests.get(f"{BASE_URL}/v1/healthz", timeout=5)
        assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
        data = resp.json()
        assert "status" in data, "Missing 'status' field"
        assert data["status"] == "ok", f"Status is {data['status']}, not 'ok'"
        assert "contexts_loaded" in data, "Missing 'contexts_loaded'"
        log(f"✓ Healthz OK — uptime: {data.get('uptime_seconds', 0)}s")
        return True
    except Exception as e:
        log(f"✗ Healthz failed: {e}", "ERROR")
        return False

def test_metadata():
    """Test GET /v1/metadata"""
    log("Testing /v1/metadata...")
    try:
        resp = requests.get(f"{BASE_URL}/v1/metadata", timeout=5)
        assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
        data = resp.json()
        required = ["team_name", "model", "version"]
        for field in required:
            assert field in data, f"Missing '{field}'"
        log(f"✓ Metadata OK — team: {data.get('team_name')}, version: {data.get('version')}")
        return True
    except Exception as e:
        log(f"✗ Metadata failed: {e}", "ERROR")
        return False

def test_context_storage():
    """Test POST /v1/context"""
    log("Testing /v1/context...")
    
    contexts = [
        {
            "scope": "category",
            "context_id": "dentists",
            "version": 1,
            "payload": {
                "slug": "dentists",
                "display_name": "Dentists",
                "voice": {"tone": "peer_clinical"}
            },
            "delivered_at": datetime.utcnow().isoformat() + "Z"
        },
        {
            "scope": "merchant",
            "context_id": "m_001_drmeera",
            "version": 1,
            "payload": {
                "identity": {
                    "name": "Dr. Meera's Dental Clinic",
                    "owner_first_name": "Meera",
                    "category_slug": "dentists",
                    "city": "Delhi"
                },
                "performance": {
                    "views": 2410,
                    "calls": 18,
                    "ctr": 0.021
                },
                "offers": [
                    {
                        "id": "o_001",
                        "title": "Dental Cleaning @ ₹299",
                        "status": "active"
                    }
                ]
            },
            "delivered_at": datetime.utcnow().isoformat() + "Z"
        },
        {
            "scope": "trigger",
            "context_id": "trg_001_research",
            "version": 1,
            "payload": {
                "id": "trg_001",
                "kind": "research_digest",
                "scope": "merchant",
                "merchant_id": "m_001_drmeera",
                "payload": {
                    "category": "dentists",
                    "finding": "3-month fluoride recall cuts caries recurrence 38% better than 6-month",
                    "source": "JIDA Oct 2026"
                },
                "suppression_key": "research:dentists:2026-W17"
            },
            "delivered_at": datetime.utcnow().isoformat() + "Z"
        }
    ]
    
    try:
        for ctx in contexts:
            resp = requests.post(
                f"{BASE_URL}/v1/context",
                json=ctx,
                timeout=5
            )
            assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
            data = resp.json()
            assert "accepted" in data, "Missing 'accepted'"
            assert data["accepted"] == True, "Context not accepted"
            assert "ack_id" in data, "Missing 'ack_id'"
            if VERBOSE:
                log(f"  Stored {ctx['scope']}:{ctx['context_id']} → {data['ack_id']}")
        
        log(f"✓ Context storage OK — {len(contexts)} contexts stored")
        return True
    except Exception as e:
        log(f"✗ Context storage failed: {e}", "ERROR")
        return False

def test_tick():
    """Test POST /v1/tick"""
    log("Testing /v1/tick...")
    
    try:
        payload = {
            "window_id": "test_tick_001",
            "actions": [
                {
                    "action_id": "act_001",
                    "trigger_id": "trg_001_research",
                    "merchant_id": "m_001_drmeera",
                    "category_id": "dentists"
                }
            ]
        }
        
        resp = requests.post(
            f"{BASE_URL}/v1/tick",
            json=payload,
            timeout=5
        )
        
        assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
        data = resp.json()
        
        required_fields = ["window_id", "tick_timestamp", "total_actions", "replies"]
        for field in required_fields:
            assert field in data, f"Missing '{field}'"
        
        assert len(data["replies"]) > 0, "No replies generated"
        reply = data["replies"][0]
        
        if reply.get("success"):
            assert "composition" in reply, "Missing 'composition' in successful reply"
            comp = reply["composition"]
            comp_fields = ["message", "cta", "send_as", "suppression_key", "rationale"]
            for field in comp_fields:
                assert field in comp, f"Missing '{field}' in composition"
            
            if VERBOSE:
                log(f"  Message: {comp['message'][:80]}...")
                log(f"  CTA: {comp['cta']}")
                log(f"  Send as: {comp['send_as']}")
                log(f"  Scores: {comp.get('scores', {})}")
        
        log(f"✓ Tick OK — composed {data.get('successful_compositions', 0)} messages")
        return True
    except Exception as e:
        log(f"✗ Tick failed: {e}", "ERROR")
        if VERBOSE:
            import traceback
            traceback.print_exc()
        return False

def test_reply():
    """Test POST /v1/reply"""
    log("Testing /v1/reply...")
    
    try:
        payload = {
            "message_id": "msg_act_001",
            "merchant_id": "m_001_drmeera",
            "reply_text": "Yes please, pull it for me",
            "reply_timestamp": datetime.utcnow().isoformat() + "Z"
        }
        
        resp = requests.post(
            f"{BASE_URL}/v1/reply",
            json=payload,
            timeout=5
        )
        
        assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
        data = resp.json()
        
        required = ["message_id", "intent_detected", "next_action"]
        for field in required:
            assert field in data, f"Missing '{field}'"
        
        if VERBOSE:
            log(f"  Intent detected: {data['intent_detected']}")
            log(f"  Next action: {data['next_action']}")
        
        log(f"✓ Reply handling OK — intent: {data['intent_detected']}")
        return True
    except Exception as e:
        log(f"✗ Reply handling failed: {e}", "ERROR")
        return False

def test_payload_size_limit():
    """Test that oversized payloads are rejected"""
    log("Testing payload size limit...")
    
    try:
        # Create a payload just under limit
        large_payload = "x" * (499 * 1024)
        
        payload = {
            "scope": "merchant",
            "context_id": "m_test_large",
            "version": 1,
            "payload": {"data": large_payload},
            "delivered_at": datetime.utcnow().isoformat() + "Z"
        }
        
        resp = requests.post(
            f"{BASE_URL}/v1/context",
            json=payload,
            timeout=5
        )
        
        # Should succeed
        assert resp.status_code == 200, f"Undersized payload rejected: {resp.status_code}"
        
        # Now test oversized
        huge_payload = "x" * (600 * 1024)
        payload["payload"]["data"] = huge_payload
        
        resp = requests.post(
            f"{BASE_URL}/v1/context",
            json=payload,
            timeout=5
        )
        
        # Should be rejected
        assert resp.status_code == 413, f"Oversized payload not rejected: {resp.status_code}"
        
        log("✓ Payload size limit OK — enforced at 500KB")
        return True
    except Exception as e:
        log(f"✗ Payload size limit test failed: {e}", "ERROR")
        return False

def test_action_cap():
    """Test that actions per tick are capped"""
    log("Testing action cap per tick...")
    
    try:
        # Create 25 actions (cap is 20)
        actions = []
        for i in range(25):
            actions.append({
                "action_id": f"act_{i:03d}",
                "trigger_id": "trg_001_research",
                "merchant_id": "m_001_drmeera"
            })
        
        payload = {
            "window_id": "test_action_cap",
            "actions": actions
        }
        
        resp = requests.post(
            f"{BASE_URL}/v1/tick",
            json=payload,
            timeout=5
        )
        
        # Should be rate-limited
        assert resp.status_code == 429, f"Action cap not enforced: {resp.status_code}"
        
        log("✓ Action cap OK — enforced at 20 per tick")
        return True
    except Exception as e:
        log(f"✗ Action cap test failed: {e}", "ERROR")
        return False

def main():
    """Run all tests."""
    log("=" * 60)
    log("Vera Message Engine — Local Test Harness")
    log("=" * 60)
    
    # Check if server is running
    try:
        requests.get(f"{BASE_URL}/v1/healthz", timeout=2)
    except:
        log(f"✗ Cannot connect to bot at {BASE_URL}", "ERROR")
        log("Make sure bot is running: python app.py", "INFO")
        return False
    
    results = []
    
    # Run tests
    results.append(("Health Check", test_healthz()))
    results.append(("Metadata", test_metadata()))
    results.append(("Context Storage", test_context_storage()))
    results.append(("Tick Processing", test_tick()))
    results.append(("Reply Handling", test_reply()))
    results.append(("Payload Size Limit", test_payload_size_limit()))
    results.append(("Action Cap", test_action_cap()))
    
    # Summary
    log("=" * 60)
    log("Test Summary")
    log("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status:8} — {name}")
    
    log("=" * 60)
    log(f"Result: {passed}/{total} tests passed", "INFO" if passed == total else "ERROR")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
