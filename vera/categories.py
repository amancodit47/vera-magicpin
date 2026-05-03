"""Category-specific voice, tone, and offer rules for Vera."""

CATEGORY_RULES = {
    "dentists": {
        "slug": "dentists",
        "display_name": "Dentists",
        "voice": {
            "tone": "peer_clinical",
            "register": "respectful_collegial",
            "code_mix": "hindi_english_natural",
            "vocab_allowed": [
                "fluoride varnish", "scaling", "caries", "occlusion", "bruxism",
                "endodontic", "periodontal", "implant", "aligner", "veneer",
                "OPG", "IOPA", "RCT", "CAD/CAM", "zirconia", "PFM"
            ],
            "vocab_taboo": [
                "guaranteed", "100% safe", "completely cure", "miracle", 
                "best in city", "doctor approved"
            ]
        },
        "offer_patterns": {
            "high_compulsion": "service_at_price",
            "examples": ["Dental Cleaning @ ₹299", "Root Canal @ ₹2,999"]
        },
        "peer_stats_context": "metro_solo_practices_2026",
        "seasonal": {
            "festivals": ["new_year", "wedding_season"],
            "patterns": {
                "wedding_season": "preventive + cosmetic (whitening, aligners)",
                "new_year": "annual checkups, preventive awareness"
            }
        }
    },
    "salons": {
        "slug": "salons",
        "display_name": "Salons",
        "voice": {
            "tone": "warm_confident",
            "register": "aspirational_accessible",
            "code_mix": "hindi_english_natural",
            "vocab_allowed": [
                "bridal", "engagement", "pre-wedding", "skin-prep", "trial",
                "hydrating", "scalp care", "keratin", "threading", "bleach"
            ],
            "vocab_taboo": [
                "guarantee results", "permanent", "risk-free", "best in town"
            ]
        },
        "offer_patterns": {
            "high_compulsion": "service_at_price_with_bundle",
            "examples": ["Bridal Package @ ₹5,999", "Threading + Facial @ ₹599"]
        },
        "seasonal": {
            "festivals": ["wedding_season", "festival_season"],
            "patterns": {
                "wedding_season": "bridal, skin-prep, party looks",
                "festival_season": "fresh looks, festival offers"
            }
        }
    },
    "restaurants": {
        "slug": "restaurants",
        "display_name": "Restaurants",
        "voice": {
            "tone": "energetic_social",
            "register": "casual_relatable",
            "code_mix": "hindi_english_natural",
            "vocab_allowed": [
                "IPL", "weekend", "festive", "promotion", "corporate", 
                "group order", "combo", "delivery", "dine-in"
            ],
            "vocab_taboo": [
                "healthiest", "safest", "never better", "impossible to miss"
            ]
        },
        "offer_patterns": {
            "high_compulsion": "combo_or_occasion_based",
            "examples": ["IPL Match Day: 2 Pizzas @ ₹499", "Corporate Thali @ ₹149"]
        },
        "seasonal": {
            "festivals": ["ipl_season", "festivals", "weekends"],
            "patterns": {
                "ipl_season": "group offers, live viewing",
                "festivals": "celebratory combos, family packs"
            }
        }
    },
    "gyms": {
        "slug": "gyms",
        "display_name": "Gyms",
        "voice": {
            "tone": "motivational_real",
            "register": "peer_coach",
            "code_mix": "hindi_english_natural",
            "vocab_allowed": [
                "transformation", "strength", "flexibility", "cardio", 
                "nutrition", "goal", "milestone", "challenge"
            ],
            "vocab_taboo": [
                "guaranteed results", "lose weight fast", "impossible body", 
                "magic formula"
            ]
        },
        "offer_patterns": {
            "high_compulsion": "membership_with_trial",
            "examples": ["3-Month Membership @ ₹4,999", "First Class Free"]
        },
        "seasonal": {
            "festivals": ["new_year", "summer_season"],
            "patterns": {
                "new_year": "resolution season, transformation focus",
                "summer_season": "beach body, outdoor activities"
            }
        }
    },
    "pharmacies": {
        "slug": "pharmacies",
        "display_name": "Pharmacies",
        "voice": {
            "tone": "helpful_trustworthy",
            "register": "advisory_professional",
            "code_mix": "hindi_english_natural",
            "vocab_allowed": [
                "refill", "chronic", "compliance", "wellness", "preventive",
                "generic", "branded", "delivery", "consultation"
            ],
            "vocab_taboo": [
                "cure", "guarantee", "miracle drug", "don't need doctor"
            ]
        },
        "offer_patterns": {
            "high_compulsion": "service_based",
            "examples": ["Free Consultation", "Prescription Refill - Quick Order"]
        },
        "seasonal": {
            "festivals": ["allergy_season", "monsoon"],
            "patterns": {
                "monsoon": "allergy awareness, immunity boosters",
                "allergy_season": "seasonal allergy relief"
            }
        }
    }
}

def get_category_rules(category: str) -> dict:
    """Get category-specific rules."""
    return CATEGORY_RULES.get(category, {})

def get_voice_for_category(category: str) -> dict:
    """Get voice/tone rules for a category."""
    rules = get_category_rules(category)
    return rules.get("voice", {})

def should_use_merchant_name(category: str) -> bool:
    """Whether to use merchant's first name in this category."""
    return category in ["dentists", "salons", "gyms", "restaurants"]

def get_emoji_for_category(category: str) -> str:
    """Get category-appropriate emoji."""
    emojis = {
        "dentists": "🦷",
        "salons": "💇",
        "restaurants": "🍽️",
        "gyms": "💪",
        "pharmacies": "💊"
    }
    return emojis.get(category, "✨")
