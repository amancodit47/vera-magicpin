# Vera Message Engine — Quick Reference

**Version**: 1.0.0  
**Last Updated**: May 2, 2026

## 📁 Project Structure

```
magicpin-ai-challenge/
├── README.md                    # Main documentation (START HERE)
├── ARCHITECTURE.md              # System design & data flow
├── SCORING_GUIDE.md            # How messages are scored (0-50)
├── QUICK_REFERENCE.md          # This file
│
├── app.py                       # Flask API server (main entrypoint)
├── requirements.txt             # Python dependencies
│
├── vera/                        # Core engine
│   ├── __init__.py
│   ├── composer.py              # Message composition logic
│   ├── context_store.py         # Stateful context management
│   └── categories.py            # Category rules (tone, vocab, offers)
│
├── test_harness.py              # Local API testing script
├── generate_test_contexts.py    # Generate sample test data
│
├── Dockerfile                   # Container definition
├── docker-compose.yml           # Docker Compose for dev/test
├── start.sh / start.bat         # Quick start scripts
│
├── .gitignore
├── challenge-brief.md           # Original challenge
├── challenge-testing-brief.md   # Test contract
├── judge_simulator.py           # Official judge (from starter pack)
├── dataset/                     # Base dataset seeds
├── examples/                    # API + case study examples
└── engagement-design.md         # Product research
```

---

## 🚀 Quick Start

### 1. **Local Development** (Fastest)

```bash
# Option A: Use quick start script
./start.sh  # macOS/Linux
# or
.\start.bat  # Windows

# Option B: Manual setup
pip install -r requirements.txt
python app.py
```

Bot runs on `http://localhost:5000`

### 2. **With Docker**

```bash
docker-compose up
```

Bot runs on `http://localhost:5000`

### 3. **Test Locally**

```bash
python test_harness.py --verbose
```

Tests all 5 endpoints + edge cases.

---

## 🌐 API Endpoints

| Endpoint | Method | Purpose | Stateless |
|----------|--------|---------|-----------|
| `/v1/healthz` | GET | Health + context count | Yes |
| `/v1/metadata` | GET | Bot info + approach | Yes |
| `/v1/context` | POST | Store context (idempotent) | No |
| `/v1/tick` | POST | Compose messages | No |
| `/v1/reply` | POST | Handle reply intent | No |

### Request Examples

```bash
# Health
curl http://localhost:5000/v1/healthz

# Store merchant context
curl -X POST http://localhost:5000/v1/context \
  -H "Content-Type: application/json" \
  -d @- << 'EOF'
{
  "scope": "merchant",
  "context_id": "m_001_drmeera",
  "version": 1,
  "payload": {
    "identity": {"name": "Dr. Meera's Dental Clinic"},
    "performance": {"calls": 18, "ctr": 0.021}
  },
  "delivered_at": "2026-04-29T10:00:00Z"
}
EOF

# Compose message via tick
curl -X POST http://localhost:5000/v1/tick \
  -H "Content-Type: application/json" \
  -d @- << 'EOF'
{
  "window_id": "tick_001",
  "actions": [
    {"action_id": "a1", "trigger_id": "t1", "merchant_id": "m_001_drmeera"}
  ]
}
EOF
```

---

## 🎯 Core Components

### `vera/composer.py` — Message Engine

```python
from vera.composer import compose

result = compose(
    category="dentists",
    merchant={...},           # Identity, performance, offers
    trigger={...},            # Kind, payload, suppression_key
    customer={...}            # Optional: name, preferences, event
)

# Returns:
{
    "message": "Dr. Meera, JIDA's Oct...",
    "cta": "Yes, pull it",
    "send_as": "vera",
    "suppression_key": "research:dentists:2026-W17",
    "rationale": "Clinical peer tone...",
    "scores": {
        "decision_quality": 8,
        "specificity": 8,
        "category_fit": 9,
        "merchant_fit": 8,
        "engagement_compulsion": 8
    }
}
```

### Trigger Types Supported

- `research_digest` — Industry research, merchant-facing
- `recall_due` — Service recall window open, customer-facing
- `perf_dip` — Metric down week-over-week, merchant-facing
- `offer_spike` — Offer performing well, merchant-facing
- `regulation_change` — Compliance/regulatory alert, merchant-facing
- `bridal_followup` — Wedding-bound customer, customer-facing

### Category Rules

**Dentists** → Peer clinical, collegial, evidence-based  
**Salons** → Warm confident, aspirational, relatable  
**Restaurants** → Energetic social, casual, event-driven  
**Gyms** → Motivational real, peer coach, transparent  
**Pharmacies** → Helpful trustworthy, advisory, professional

---

## 📊 Scoring Rubric (0–50)

Each message scored 0–10 on 5 dimensions:

| Dimension | Definition | Perfect |
|-----------|-----------|---------|
| **Decision Quality** | Right signal for NOW | Combines trigger + merchant state + category fit |
| **Specificity** | Real numbers, dates, offers | "190 people", "Wed 6pm", "₹299", "JIDA Oct 2026" |
| **Category Fit** | Tone matches business | Tone unmistakable from category perspective |
| **Merchant Fit** | Personalized to real facts | References actual performance, offers, cohort |
| **Engagement Compulsion** | Merchant will reply | Clear reason + urgency + low-friction CTA |

**Target**: 45–50/50

---

## 🔧 Configuration

### Environment Variables

```bash
PORT=5000           # API port (default 5000)
FLASK_ENV=development  # debug mode
DEBUG=True         # Enable Flask debug
```

### Rate Limits & Caps

- **Payload size**: 500 KB max
- **Actions per tick**: 20 max
- **Timeout**: 30 seconds
- **Judge rate**: 10 req/sec

---

## 🧪 Testing

### Unit / Integration Testing

```bash
python test_harness.py
```

Tests:
- Health check
- Metadata endpoint
- Context storage (idempotence)
- Tick processing
- Reply handling
- Payload size limit
- Action cap

### With Judge Simulator

```bash
# Set in judge_simulator.py:
# LLM_PROVIDER = "openai" or "anthropic"
# LLM_API_KEY = your_key_here
# BOT_URL = "http://localhost:5000"

python judge_simulator.py
```

Runs full 30-case test suite, returns scores.

---

## 📈 Composition Flow

```
POST /v1/tick
    ↓
For each action:
    ├─ Retrieve merchant context
    ├─ Retrieve trigger context
    ├─ Call composer.compose()
    │   ├─ Route by trigger.kind
    │   ├─ Load category rules
    │   ├─ Extract merchant signals
    │   ├─ Build message + CTA
    │   └─ Self-score on 5 dimensions
    ├─ Store in conversation history
    └─ Return reply with composition
    ↓
Batch response with all replies
```

---

## 💡 Key Design Decisions

### 1. Deterministic, Not Generative
- Every message from templates + context
- No LLM calls (fast, cheap, reproducible)
- Easy to debug and iterate

### 2. Trigger-First
- Route by WHY we're messaging (trigger.kind)
- Not by "what should we say to all merchants"
- Each trigger has its own strategy

### 3. One Signal Per Message
- Choose the strongest lever for NOW
- Don't list all available facts
- Focus beats breadth

### 4. Stateful Context
- Remember what we asked before (conversation history)
- Detect intent changes
- Avoid repetition

### 5. Category-Specific Voice
- Dentist ≠ Salon ≠ Restaurant
- Voice rules as data, not logic
- Easy to A/B test

---

## 🚢 Deployment

### Local
```bash
python app.py
```

### Production (Gunicorn)
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Cloud Options
- **AWS**: EC2 + Gunicorn, or Lambda
- **GCP**: Cloud Run, or Compute Engine
- **Azure**: App Service, or Container Instances
- **Docker**: Use Dockerfile for any platform

### Horizontal Scaling
```
Load Balancer
    ├─ Bot 1 (5K merchants)
    ├─ Bot 2 (5K merchants)
    └─ Bot 3 (5K merchants)
         ↓
      Redis (shared state)
```

---

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| **README.md** | Overview, setup, API contract, case studies |
| **ARCHITECTURE.md** | System design, data flow, scaling |
| **SCORING_GUIDE.md** | Scoring rubric, examples, common mistakes |
| **QUICK_REFERENCE.md** | This file — commands and quick lookup |

---

## 🐛 Debugging

### Enable Verbose Logging

```python
# In app.py
logger.setLevel(logging.DEBUG)
```

### Check Context Store

```python
from vera.context_store import get_context_store
store = get_context_store()
print(store.get_health())
```

### Trace Composition

```python
from vera.composer import compose

result = compose(category, merchant, trigger, customer)
print(result["rationale"])  # Why this message?
print(result["scores"])     # Dimension scores
```

### Validate Merchant Data

```python
merchant_ctx = store.get_context("merchant", "m_001_drmeera")
print(f"Offers: {merchant_ctx['offers']}")
print(f"Performance: {merchant_ctx['performance']}")
```

---

## 📋 Checklist Before Submission

- [ ] All 5 endpoints working (`test_harness.py --verbose`)
- [ ] Bot runs on public URL
- [ ] Judge can call `/healthz`, `/metadata`, all endpoints
- [ ] Contexts stored idempotently (re-post same version = no-op)
- [ ] `POST /v1/tick` composes messages deterministically
- [ ] `POST /v1/reply` detects merchant intent
- [ ] Messages score 40+/50 on judge's rubric
- [ ] README.md explains approach
- [ ] No external API calls (except judge)
- [ ] Timeout: all responses <30s

---

## 🎓 Learning Resources

### Understanding the Challenge
1. Read `challenge-brief.md` (full context)
2. Review `examples/case-studies.md` (10 scored examples)
3. Check `SCORING_GUIDE.md` for rubric details

### Building the Engine
1. Study `vera/composer.py` (composition strategy)
2. Review `vera/categories.py` (category rules)
3. Examine `vera/context_store.py` (state management)

### Testing & Iteration
1. Run `test_harness.py` for local validation
2. Run `judge_simulator.py` for full scoring
3. Use `generate_test_contexts.py` for manual testing

---

## ❓ FAQ

**Q: Can I use an LLM?**  
A: Yes, but you won't score as high. Deterministic logic performs better for reproducibility.

**Q: How do I add a new trigger type?**  
A: Add method `_compose_trigger_name()` in `vera/composer.py`, register in `compose()` router.

**Q: How do I update category rules?**  
A: Edit `vera/categories.py` CATEGORY_RULES dict, redeploy.

**Q: How do I scale to 100K merchants?**  
A: Use horizontal scaling with Redis for shared state (see ARCHITECTURE.md).

**Q: What if merchant data is incomplete?**  
A: Composer uses `.get()` with defaults, falls back to generic composition.

---

## 📞 Support

**Issues?** Check these in order:
1. `README.md` — Setup + API contract
2. `ARCHITECTURE.md` — System design
3. `SCORING_GUIDE.md` — Scoring details
4. `test_harness.py` output — Endpoint validation

---

**Ready to submit?** See [README.md](README.md) for submission checklist.
