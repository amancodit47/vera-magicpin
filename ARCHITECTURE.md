# Vera Message Engine - Architecture Guide

**Document**: Technical Architecture  
**Version**: 1.0.0  
**Last Updated**: May 2, 2026

---

## Table of Contents

1. [System Overview](#system-overview)
2. [Core Components](#core-components)
3. [Data Flow](#data-flow)
4. [Message Composition Strategy](#message-composition-strategy)
5. [Context Management](#context-management)
6. [API Design](#api-design)
7. [Scaling Considerations](#scaling-considerations)

---

## System Overview

Vera is a **stateful, deterministic** message composition engine that powers merchant engagement over WhatsApp.

### Key Principles

1. **Deterministic, not generative** — Every message is composed from templates + context, never hallucinated
2. **Event-driven** — We only compose when something *happened*: research published, metric shifted, recall due, etc.
3. **Context-aware** — Every message references real merchant data: performance, offers, conversation history
4. **Category-specific** — Tone, vocabulary, offer patterns vary by business type
5. **Stateful** — We remember what we asked before to avoid repetition and detect intent changes

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Judge / External System                   │
└─────────────┬──────────────────────────────────────┬─────────┘
              │                                      │
       ┌──────▼─────┐                      ┌────────▼──────┐
       │  POST       │                      │  GET / POST   │
       │  /context   │                      │  /tick /reply │
       │             │                      │               │
└──────┴─────────────┴──────────────────────┴───────────────┘
              │                                      │
       ┌──────▼──────────────────────────────────────▼──────┐
       │             Flask API Server (app.py)              │
       │  • Health check  • Metadata  • Context mgmt        │
       │  • Tick processing  • Reply handling               │
       └──────┬──────────────────────────────────────┬──────┘
              │                                      │
       ┌──────▼────────────────────────────────────▼──┐
       │          Context Store (in-memory)           │
       │  • Category, Merchant, Customer, Trigger    │
       │  • Conversation history                     │
       │  • Version tracking                         │
       └──────┬────────────────────────────────────┬─┘
              │                                    │
       ┌──────▼─────────────┐  ┌─────────────────▼──┐
       │  Composer (core)   │  │  Category Rules    │
       │  • Route by type   │  │  • Tone/Voice      │
       │  • Compose msg     │  │  • Vocab           │
       │  • Generate CTA    │  │  • Offers          │
       │  • Score output    │  │  • Seasonal        │
       └────────────────────┘  └────────────────────┘
```

---

## Core Components

### 1. Flask API Server (`app.py`)

The HTTP interface that the judge calls.

**Responsibilities:**
- Accept context pushes (POST /v1/context)
- Process ticks: batch compose operations (POST /v1/tick)
- Handle merchant/customer replies (POST /v1/reply)
- Health checks (GET /v1/healthz)
- Metadata (GET /v1/metadata)

**Key Properties:**
- Stateless (state managed by ContextStore)
- Non-blocking (no long computations)
- Timeout-safe (all ops under 30s)
- Scalable (can run multiple instances with Redis for state)

### 2. Context Store (`vera/context_store.py`)

Stateful in-memory storage for all contexts.

**Manages:**
- Category definitions (tone, vocab, seasonal patterns)
- Merchant profiles (identity, performance, offers, conversation history)
- Customer profiles (preferences, life events, engagement level)
- Triggers (research, recall, dip, spike, compliance, seasonal)

**Key Methods:**
```python
store_context(scope, context_id, version, payload, delivered_at)
  → Idempotent by (scope, context_id, version)
  → Returns ACK with ack_id

get_context(scope, context_id)
  → Returns the payload

add_conversation_history(merchant_id, msg_id, msg_data)
  → Track sent messages for context

get_conversation_history(merchant_id, limit=5)
  → Recent conversation for dedup + intent detection
```

**Storage Format:**
```python
{
  "merchant:m_001_drmeera": {
    "scope": "merchant",
    "context_id": "m_001_drmeera",
    "version": 3,
    "payload": {...},
    "stored_at": "...",
    "ack_id": "ack_abc123"
  }
}
```

### 3. Message Composer (`vera/composer.py`)

The core composition engine. Deterministic, no external calls.

**Flow:**

```
compose(category, merchant, trigger, customer?)
  ├─ Extract trigger type (trigger["kind"])
  ├─ Route to strategy:
  │  ├─ research_digest → _compose_research_digest()
  │  ├─ recall_due → _compose_recall_reminder()
  │  ├─ perf_dip → _compose_perf_intervention()
  │  ├─ offer_spike → _compose_offer_promotion()
  │  ├─ regulation_change → _compose_compliance_alert()
  │  ├─ bridal_followup → _compose_bridal_followup()
  │  └─ [unknown] → _compose_generic()
  ├─ Load category rules (voice, tone, vocab, emojis)
  ├─ Extract merchant signals (performance, offers, history)
  ├─ Build message:
  │  ├─ Select lead: strongest signal for right now
  │  ├─ Add specificity: real numbers, dates, prices
  │  ├─ Match category tone
  │  ├─ Personalize with merchant facts
  │  └─ Create low-friction CTA
  ├─ Self-score on 5 dimensions
  └─ Return structured output
```

**Output Structure:**
```json
{
  "message": "Dr. Meera, JIDA's Oct issue landed...",
  "cta": "Yes, pull it",
  "send_as": "vera",
  "suppression_key": "research:dentists:2026-W17",
  "rationale": "Clinical peer tone, specific merchant segment...",
  "scores": {
    "decision_quality": 8,
    "specificity": 8,
    "category_fit": 9,
    "merchant_fit": 8,
    "engagement_compulsion": 8
  }
}
```

### 4. Category Rules (`vera/categories.py`)

Structured rules for each business category.

**Per-Category:**
- **Voice**: Tone, register, code-mix, allowed vocab, taboo words
- **Offer patterns**: High-compulsion offer types
- **Seasonal**: Festivals, seasonal patterns
- **Peer stats**: Benchmarks for comparison

**Example: Dentists**
```python
{
  "tone": "peer_clinical",
  "register": "respectful_collegial",
  "vocab_allowed": [
    "fluoride varnish", "scaling", "caries", "endodontic", "RCT", ...
  ],
  "vocab_taboo": [
    "guaranteed", "100% safe", "completely cure", "best in city"
  ],
  "offer_patterns": {
    "high_compulsion": "service_at_price",
    "examples": ["Dental Cleaning @ ₹299", "Root Canal @ ₹2,999"]
  }
}
```

---

## Data Flow

### Initialization / Warmup (T-0 to T-15 min)

1. Judge calls `GET /v1/healthz`
   - Bot responds with `status: ok`, `contexts_loaded: {category: 0, merchant: 0, ...}`

2. Judge calls `GET /v1/metadata`
   - Bot responds with team info, model choice, version

3. Judge pushes contexts:
   ```
   POST /v1/context (categories)
   POST /v1/context (merchants × 50)
   POST /v1/context (customers × 200)
   POST /v1/context (triggers × 100)
   ```
   - ContextStore stores all with version tracking
   - Each context is idempotent

### Test Window (T-15 min to T-75 min)

Every 5 minutes, judge calls `POST /v1/tick`:

```json
{
  "window_id": "tick_2026_W17_060",
  "actions": [
    {
      "action_id": "act_001",
      "trigger_id": "trg_042",
      "merchant_id": "m_015",
      "customer_id": "c_033"
    },
    ...
  ]
}
```

For each action:
1. Retrieve contexts: merchant, trigger, customer (if provided)
2. Call composer: `compose(category, merchant, trigger, customer)`
3. Store result in conversation history
4. Return reply in batch response

### Reply Handling (Adaptive)

Judge sometimes calls `POST /v1/reply` with a merchant's response:

```json
{
  "message_id": "msg_act_001",
  "merchant_id": "m_015",
  "reply_text": "Yes, send it",
  "reply_timestamp": "2026-04-29T10:20:00Z"
}
```

Bot:
1. Detects intent (positive, postpone, gratitude, clarification, auto-reply)
2. Stores in conversation history
3. Next tick's composition can check history and avoid repetition

### Scoring

After submission, judge evaluates each composed message:
- **Decision Quality** — Did you pick the right signal?
- **Specificity** — Real numbers, dates, prices?
- **Category Fit** — Tone matches business type?
- **Merchant Fit** — Personalized with real facts?
- **Engagement Compulsion** — Will merchant reply?

Each scored 0-10, total 50.

---

## Message Composition Strategy

### Trigger-Driven Routing

We don't ask "What should we say?" We ask "Why are we reaching out *now*?"

#### Research Digest
- **Context**: Industry research published relevant to merchant's specialization
- **Strategy**: Establish credibility + reciprocity + low-friction ask
- **Example**: "JIDA's Oct issue landed — one item relevant to your high-risk adult cohort..."
- **CTA**: "Yes, pull it" / "Send it"

#### Recall Due
- **Context**: Customer's service recall window opened (e.g., 6-month cleaning)
- **Strategy**: Specific dates + price + personalization + language preference
- **Example**: "It's been 5 months — your 6-month cleaning recall is ready. Wed 5 Nov 6pm or Thu 6 Nov 5pm?"
- **CTA**: "Reply 1 or 2" or "Book now"

#### Performance Dip
- **Context**: Metric dropped (views, calls, CTR) week-over-week
- **Strategy**: Acknowledge + offer control + category-specific tactics
- **Example**: "Your calls dipped 12% — post-IPL effect? Run a quick 'hangover combo' offer..."
- **CTA**: "Yes, let's fight it"

#### Offer Spike
- **Context**: An active offer is performing well
- **Strategy**: Nudge to extend or adjust audience
- **Example**: "Your ₹299 offer is doing great. Keep it live or tweak?"
- **CTA**: "Keep it"

#### Compliance / Regulation
- **Context**: Regulatory change or requirement deadline
- **Strategy**: Alert + summary + low-friction review
- **Example**: "DCI updated radiograph guidelines — worth reviewing. I have the 2-page summary."
- **CTA**: "Send it"

#### Bridal Followup (Salons)
- **Context**: Wedding-bound customer in skin-prep window
- **Strategy**: Specific days-to-wedding + program structure + preference honored
- **Example**: "196 days to your wedding — perfect for 30-day skin-prep. Shall I book your Saturday 4pm?"
- **CTA**: "Yes, confirm"

### Specificity Framework

**Generic ❌** → **Specific ✅**

| Dimension | Generic | Specific |
|-----------|---------|----------|
| **Time** | "Soon" | "Wed 5 Nov, 6pm" |
| **Price** | "Offer" | "₹299" or "₹2,999" |
| **Metric** | "Your sales are down" | "Your calls dipped 50% this week" |
| **Audience** | "Your customers" | "Your 124 high-risk adult patients" |
| **Scope** | "We have research" | "JIDA Oct 2026 p.14" |
| **Benefit** | "Better results" | "38% caries reduction" |

### Category Tone Profiles

#### Dentists — "Peer Clinical"
- Tone: Respectful, collegial, evidence-based
- Vocab: Technical (caries, endodontic, periodontal)
- Avoid: Hype, overclaims, guarantee language
- Salutation: "Dr. {first_name}"
- Example: "Worth a look — 2,100-patient trial. JIDA Oct 2026 p.14"

#### Salons — "Warm Confident"
- Tone: Aspirational, relatable, modern
- Vocab: Lifestyle (bridal, engagement, skin-prep, trial)
- Avoid: Clinical jargon
- Salutation: "{First_name}" or owner name
- Example: "Lakshmi from Studio11. 196 days to your wedding..."
- Emoji: 💇, 💍 (appropriate use)

#### Restaurants — "Energetic Social"
- Tone: Casual, event-driven, fun
- Vocab: Occasions (IPL, festival, corporate, weekend)
- Avoid: Health claims
- Salutation: Informal, direct
- Example: "IPL ended — post-hangover combo idea..."
- Emoji: 🍽️, ✨

#### Gyms — "Motivational Real"
- Tone: Peer coach, ambitious but achievable
- Vocab: Goals (transformation, milestone, challenge, strength)
- Avoid: "Impossible body", "fast results"
- Salutation: First name, casual
- Example: "New Year resolution season — transformation focus..."

#### Pharmacies — "Helpful Trustworthy"
- Tone: Advisory, professional, supportive
- Vocab: Health (refill, chronic, compliance, preventive, wellness)
- Avoid: Medical claims, "cure"
- Salutation: Formal
- Example: "Chronic refill reminder — weekly auto-order?"

---

## Context Management

### Version Tracking

Each context has a `version` number. Higher version replaces older.

**Benefits:**
- Idempotent updates (re-posting same version = no-op)
- Atomic replacements
- No race conditions with judge
- Easy to detect stale data

### Suppression Keys

Each trigger includes a `suppression_key` to prevent duplicate sends.

**Format**: `{trigger_type}:{merchant_id_or_category}:{signal_id}:{time_period}`

**Examples:**
- `research:dentists:2026-W17` — Research digest for dentists, week 17
- `recall:c_001_priya_for_m001:6mo` — Recall reminder for Priya, 6-month service
- `perf_dip:m_002_bharat_dentist_mumbai:calls:2026-W17` — Perf dip for calls, week 17
- `compliance:dci_radiograph:2026` — DCI radiograph compliance for year 2026

**Use**: Check suppression key before composing. If already sent recently, skip.

### Conversation History

Every composed message + reply is stored per merchant.

**Structure:**
```python
{
  "m_001_drmeera": [
    {
      "msg_id": "msg_act_001",
      "timestamp": "2026-04-29T10:05:00Z",
      "message": "Dr. Meera, JIDA...",
      "cta": "Yes, pull it",
      "send_as": "vera"
    },
    {
      "msg_id": "msg_act_001",
      "timestamp": "2026-04-29T10:10:00Z",
      "reply_text": "Yes please",
      "intent": "positive_engagement"
    },
    ...
  ]
}
```

**Usage:**
- Avoid repeating asks from recent messages
- Detect intent shifts (was they unsure, now they're ready)
- Add context: "You asked about X — here's Y"

---

## API Design

### Request/Response Patterns

All endpoints follow REST conventions:

| Endpoint | Method | Purpose | Idempotent |
|----------|--------|---------|-----------|
| `/v1/healthz` | GET | Health check | Yes |
| `/v1/metadata` | GET | Bot info | Yes |
| `/v1/context` | POST | Store context | Yes (by version) |
| `/v1/tick` | POST | Compose batch | No (generates new messages) |
| `/v1/reply` | POST | Handle reply | No (updates history) |

### Error Handling

**400 Bad Request** — Missing/invalid fields  
**404 Not Found** — Resource not found  
**413 Payload Too Large** — Exceeds 500 KB  
**429 Too Many Requests** — Action cap (20/tick) exceeded  
**500 Internal Server Error** — Unexpected error

**Response Format:**
```json
{
  "error": "descriptive message",
  "timestamp": "2026-04-29T10:10:00Z"
}
```

### Rate Limits & Caps

- **Payload size**: 500 KB max
- **Actions per tick**: 20 max
- **Tick timeout**: 30 seconds max
- **Judge rate**: 10 requests/sec

---

## Scaling Considerations

### Horizontal Scaling

Current architecture (in-memory state) supports:
- **Single instance**: ~10K merchants per bot
- **Multi-instance**: Use Redis for shared state

**Redis State Store (optional):**
```python
# Replace ContextStore with Redis backend
redis_client = redis.Redis(host='localhost', port=6379)

# Store: redis_client.set(f"context:{scope}:{id}", json)
# Retrieve: redis_client.get(f"context:{scope}:{id}")
```

### Load Distribution

```
                 Load Balancer
                    │
        ┌───────────┼───────────┐
        │           │           │
     Bot 1       Bot 2       Bot 3
     (5K mx)     (5K mx)     (5K mx)
        │           │           │
        └───────────┼───────────┘
                    │
                 Redis
             (shared state)
```

### Performance Targets

- **Composition time**: <100ms per message
- **Tick latency**: <1s for 20 actions
- **API response**: <500ms (incl. composition)
- **Timeout threshold**: 30s (safe buffer)

---

## Debugging & Monitoring

### Logging

All operations logged to stdout/stderr with level, timestamp, action:

```
[2026-04-29T10:05:00Z] INFO: Stored context: merchant:m_001_drmeera v3
[2026-04-29T10:05:05Z] INFO: Composed message for m_001_drmeera: act_001
[2026-04-29T10:05:10Z] WARNING: Missing context for trigger trg_042
[2026-04-29T10:05:15Z] ERROR: Composer failed for m_015: KeyError
```

### Health Metrics

`GET /v1/healthz` returns:
```json
{
  "status": "ok",
  "uptime_seconds": 3600,
  "contexts_loaded": {
    "category": 5,
    "merchant": 50,
    "customer": 200,
    "trigger": 100
  }
}
```

### Debugging Composition

For failing cases:
1. Retrieve contexts from store
2. Trace through composer logic step-by-step
3. Check category rules match
4. Validate merchant + trigger signals
5. Inspect generated message + scores

---

## Future Enhancements

### Phase 2: A/B Testing
- Store multiple message templates per trigger
- Route by feature flag or merchant segment
- Compare performance

### Phase 3: Feedback Loop
- Collect actual merchant reply rates
- Retrain composition logic
- Reward high-engagement message patterns

### Phase 4: Multi-Channel
- Extend beyond WhatsApp (SMS, email, in-app)
- Channel-specific templates
- Cross-channel suppression

---

## References

- **Challenge Brief**: [challenge-brief.md](challenge-brief.md)
- **Case Studies**: [examples/case-studies.md](examples/case-studies.md)
- **API Examples**: [examples/api-call-examples.md](examples/api-call-examples.md)
- **README**: [README.md](README.md)

---

**End of Architecture Guide**
