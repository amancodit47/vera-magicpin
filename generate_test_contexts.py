"""
Local test data generator for testing Vera bot without judge.
Generates sample context + trigger combinations.
"""

import json
from datetime import datetime, timedelta
import random

def generate_test_data():
    """Generate sample contexts for local testing."""
    
    # Categories
    categories = [
        {
            "scope": "category",
            "context_id": "dentists",
            "version": 1,
            "payload": {
                "slug": "dentists",
                "display_name": "Dentists",
                "voice": {
                    "tone": "peer_clinical",
                    "register": "respectful_collegial"
                }
            },
            "delivered_at": datetime.utcnow().isoformat() + "Z"
        },
        {
            "scope": "category",
            "context_id": "salons",
            "version": 1,
            "payload": {
                "slug": "salons",
                "display_name": "Salons",
                "voice": {
                    "tone": "warm_confident",
                    "register": "aspirational_accessible"
                }
            },
            "delivered_at": datetime.utcnow().isoformat() + "Z"
        },
        {
            "scope": "category",
            "context_id": "restaurants",
            "version": 1,
            "payload": {
                "slug": "restaurants",
                "display_name": "Restaurants",
                "voice": {
                    "tone": "energetic_social",
                    "register": "casual_relatable"
                }
            },
            "delivered_at": datetime.utcnow().isoformat() + "Z"
        }
    ]
    
    # Merchants
    merchants = [
        {
            "scope": "merchant",
            "context_id": "m_001_drmeera",
            "version": 1,
            "payload": {
                "identity": {
                    "name": "Dr. Meera's Dental Clinic",
                    "owner_first_name": "Meera",
                    "category_slug": "dentists",
                    "city": "Delhi",
                    "locality": "Lajpat Nagar"
                },
                "performance": {
                    "views": 2410,
                    "calls": 18,
                    "directions": 45,
                    "ctr": 0.021,
                    "delta_7d": {"views_pct": 0.18, "calls_pct": -0.05}
                },
                "offers": [
                    {
                        "id": "o_001",
                        "title": "Dental Cleaning @ ₹299",
                        "status": "active",
                        "started": "2026-03-01"
                    },
                    {
                        "id": "o_002",
                        "title": "Root Canal @ ₹2,999",
                        "status": "active"
                    }
                ]
            },
            "delivered_at": datetime.utcnow().isoformat() + "Z"
        },
        {
            "scope": "merchant",
            "context_id": "m_002_salon_kapra",
            "version": 1,
            "payload": {
                "identity": {
                    "name": "Studio11 Family Salon",
                    "owner_first_name": "Lakshmi",
                    "category_slug": "salons",
                    "city": "Hyderabad",
                    "locality": "Kapra"
                },
                "performance": {
                    "views": 1820,
                    "calls": 24,
                    "directions": 62,
                    "ctr": 0.032,
                    "delta_7d": {"views_pct": 0.20, "calls_pct": 0.15}
                },
                "offers": [
                    {
                        "id": "o_s_001",
                        "title": "Bridal Package @ ₹5,999",
                        "status": "active"
                    },
                    {
                        "id": "o_s_002",
                        "title": "Threading @ ₹99",
                        "status": "active"
                    }
                ]
            },
            "delivered_at": datetime.utcnow().isoformat() + "Z"
        },
        {
            "scope": "merchant",
            "context_id": "m_003_restaurant",
            "version": 1,
            "payload": {
                "identity": {
                    "name": "Spice Route Restaurant",
                    "owner_first_name": "Raj",
                    "category_slug": "restaurants",
                    "city": "Mumbai",
                    "locality": "Bandra"
                },
                "performance": {
                    "views": 5200,
                    "calls": 45,
                    "directions": 120,
                    "ctr": 0.045,
                    "delta_7d": {"views_pct": -0.10, "calls_pct": -0.12}
                },
                "offers": [
                    {
                        "id": "o_r_001",
                        "title": "IPL Special: 2 Pizzas @ ₹499",
                        "status": "active"
                    },
                    {
                        "id": "o_r_002",
                        "title": "Corporate Thali @ ₹149",
                        "status": "active"
                    }
                ]
            },
            "delivered_at": datetime.utcnow().isoformat() + "Z"
        }
    ]
    
    # Triggers
    triggers = [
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
                    "title": "3-month fluoride recall outperforms 6-month for high-risk caries",
                    "finding": "2,100-patient trial showed 38% caries reduction with 3-month vs 6-month recall protocol",
                    "source": "JIDA Oct 2026 p.14",
                    "time_to_read": "2-min"
                },
                "suppression_key": "research:dentists:2026-W17"
            },
            "delivered_at": datetime.utcnow().isoformat() + "Z"
        },
        {
            "scope": "trigger",
            "context_id": "trg_002_perf_dip",
            "version": 1,
            "payload": {
                "id": "trg_002",
                "kind": "perf_dip",
                "scope": "merchant",
                "merchant_id": "m_003_restaurant",
                "payload": {
                    "metric": "calls",
                    "delta_pct": -0.12,
                    "window": "7d",
                    "vs_baseline": 12,
                    "reason": "post_ipl_dip"
                },
                "suppression_key": "perf_dip:m_003_restaurant:calls:2026-W17"
            },
            "delivered_at": datetime.utcnow().isoformat() + "Z"
        },
        {
            "scope": "trigger",
            "context_id": "trg_003_bridal",
            "version": 1,
            "payload": {
                "id": "trg_003",
                "kind": "bridal_followup",
                "scope": "customer",
                "merchant_id": "m_002_salon_kapra",
                "customer_id": "c_001_kavya",
                "payload": {
                    "wedding_date": "2026-11-08T00:00:00Z",
                    "days_to_wedding": 196,
                    "previous_service": "bridal_trial",
                    "trial_date": "2026-09-24",
                    "preferred_slot": "Saturday 4pm"
                },
                "suppression_key": "bridal:c_001_kavya:m_002_salon_kapra"
            },
            "delivered_at": datetime.utcnow().isoformat() + "Z"
        }
    ]
    
    # Customers
    customers = [
        {
            "scope": "customer",
            "context_id": "c_001_kavya",
            "version": 1,
            "payload": {
                "name": "Kavya",
                "phone": "+91-98765-43210",
                "city": "Hyderabad",
                "language_preference": "hi_en",
                "status": "active",
                "engagement_level": "high",
                "life_event": "wedding_planning",
                "wedding_date": "2026-11-08"
            },
            "delivered_at": datetime.utcnow().isoformat() + "Z"
        }
    ]
    
    return categories + merchants + triggers + customers

def save_test_data(filename="test_contexts.json"):
    """Generate and save test data."""
    data = generate_test_data()
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Generated {len(data)} test contexts in {filename}")
    return data

if __name__ == "__main__":
    save_test_data()
