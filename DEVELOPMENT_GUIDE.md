# Vera Message Engine — Development Guide

**Version**: 1.0.0  
**For**: Team members working on iterations and improvements

---

## Project Overview

Vera is a deterministic message composition engine for merchant engagement. Messages are composed based on:
1. **Category** (dentists, salons, etc.) — determines tone/voice
2. **Merchant** (performance, offers, history) — determines personalization
3. **Trigger** (research, recall, dip) — determines routing
4. **Customer** (optional, for direct outreach) — adds specificity

**Result**: Structured message JSON with text, CTA, send-as, scores.

---

## Architecture at a Glance

```
Flask App (app.py)
    ↓
Context Store (in-memory state)
    ↓
Composer (deterministic engine)
    ├─ Category Rules (voice, tone, vocab)
    ├─ Trigger Router (5+ trigger types)
    └─ Merchant/Customer Context
```

---

## File Purpose Guide

### Core Engine
- **`vera/composer.py`** — Main composition logic. Add new trigger types here.
- **`vera/context_store.py`** — In-memory state. Extend for Redis if needed.
- **`vera/categories.py`** — Category rules. Update tone/vocab here.

### API
- **`app.py`** — Flask server, 5 endpoints. Modify request/response here.
- **`requirements.txt`** — Dependencies. Add packages here.

### Testing & Data
- **`test_harness.py`** — Local endpoint testing. Run before each change.
- **`generate_test_contexts.py`** — Sample data for manual testing.
- **`judge_simulator.py`** — Official judge. Run for scoring.

### Documentation
- **`README.md`** — Start here. User-facing docs.
- **`ARCHITECTURE.md`** — System design. Update if changing core flow.
- **`SCORING_GUIDE.md`** — Scoring rubric. Reference when optimizing.
- **`QUICK_REFERENCE.md`** — Commands & quick lookup.

### DevOps
- **`Dockerfile`** — Container definition.
- **`docker-compose.yml`** — Local dev setup.
- **`.gitignore`** — Git ignores.

---

## Common Development Tasks

### Task 1: Add a New Trigger Type

**Trigger types**: research, recall, perf_dip, offer_spike, regulation, bridal_followup, etc.

**Steps:**

1. **Understand the trigger**
   - What event triggered it?
   - Merchant-facing or customer-facing?
   - What's the unique angle?

2. **Add composer method** in `vera/composer.py`:

```python
def _compose_trigger_name(self, category: str, merchant: Dict, 
                          trigger: Dict, customer: Optional[Dict]) -> Dict:
    """Compose message for [trigger description]."""
    
    # Extract context
    payload = trigger.get("payload", {})
    merchant_name = merchant.get("identity", {}).get("owner_first_name", "there")
    
    # Build message
    message = f"..."
    cta = "..."
    rationale = "..."
    
    return {
        "message": message,
        "cta": cta,
        "send_as": "vera",  # or "merchant_on_behalf"
        "suppression_key": trigger.get("suppression_key", ""),
        "rationale": rationale,
        "scores": {
            "decision_quality": 7,
            "specificity": 7,
            "category_fit": 8,
            "merchant_fit": 7,
            "engagement_compulsion": 7
        }
    }
```

3. **Register in `compose()` router**:

```python
elif trigger_kind == "trigger_name":
    return self._compose_trigger_name(category, merchant, trigger, customer)
```

4. **Test locally**:

```bash
python generate_test_contexts.py  # Create test data
python app.py                     # Start bot
python test_harness.py --verbose  # Test endpoints
```

5. **Run judge**:

```bash
python judge_simulator.py
```

---

### Task 2: Update Category Voice

**Location**: `vera/categories.py`

**Steps:**

1. Find category in `CATEGORY_RULES`:

```python
CATEGORY_RULES = {
    "dentists": {
        "voice": {
            "tone": "peer_clinical",
            "vocab_allowed": [...],
            "vocab_taboo": [...]
        }
    }
}
```

2. Update voice rules:

```python
"voice": {
    "tone": "new_tone",
    "register": "new_register",
    "vocab_allowed": ["new", "words", ...],
    "vocab_taboo": ["avoid", "these", ...]
}
```

3. Test with case study from that category:

```bash
# Manually compose with updated rules
python -c "
from vera.composer import compose
from vera.context_store import get_context_store

store = get_context_store()
result = compose('dentists', merchant_ctx, trigger_ctx)
print(result['message'])
"
```

---

### Task 3: Improve a Specific Message

**Process**: Find failing case → Trace through logic → Adjust.

**Steps:**

1. **Identify the issue** from judge output:

```
Case: m_015 + trg_042
Score: 32/50 (failing)
Dimension breakdown:
  - Decision quality: 6/10 (weak signal choice)
  - Specificity: 5/10 (missing numbers)
  - Category fit: 8/10 (OK)
  - Merchant fit: 6/10 (generic offers)
  - Engagement: 5/10 (vague CTA)
```

2. **Reproduce locally**:

```python
from vera.context_store import get_context_store
from vera.composer import compose

store = get_context_store()
# Load merchant + trigger contexts
merchant = store.get_context("merchant", "m_015")
trigger = store.get_context("trigger", "trg_042")

result = compose("category", merchant, trigger)
print("Message:", result["message"])
print("Scores:", result["scores"])
```

3. **Improve the composition**:

- **Decision quality** → Is the trigger routing correct?
- **Specificity** → Add real numbers/dates
- **Category fit** → Match tone/vocab
- **Merchant fit** → Reference actual performance/offers
- **Engagement** → Create urgency + low-friction CTA

4. **Test again**:

```bash
python judge_simulator.py  # Re-run judge
```

---

### Task 4: Add a New Category

**Steps:**

1. **Create category rules** in `vera/categories.py`:

```python
CATEGORY_RULES = {
    "new_category": {
        "slug": "new_category",
        "display_name": "Display Name",
        "voice": {
            "tone": "tone_style",
            "register": "register_style",
            "vocab_allowed": ["word1", "word2"],
            "vocab_taboo": ["avoid1", "avoid2"]
        },
        "offer_patterns": {
            "high_compulsion": "offer_type",
            "examples": ["example1", "example2"]
        }
    }
}
```

2. **Add emoji mapping**:

```python
def get_emoji_for_category(category: str) -> str:
    emojis = {
        ...
        "new_category": "🎯"
    }
```

3. **Test composition** with mock merchant/trigger:

```python
merchant_ctx = {
    "identity": {"name": "...", "category_slug": "new_category"},
    "performance": {...},
    "offers": [...]
}
trigger_ctx = {"kind": "research_digest", ...}
result = compose("new_category", merchant_ctx, trigger_ctx)
```

---

### Task 5: Optimize for Specific Use Case

**Example**: Improve recall reminder reply rate for dentists.

**Steps:**

1. **Analyze current performance**:
   - What's the current score for recall reminders?
   - What dimension is weakest?

2. **Study case studies**:
   - Look at high-scoring recall cases in `examples/case-studies.md`
   - What makes them work?

3. **Identify improvements**:
   - Better personalization (patient type, previous service)?
   - More specific dates (exact recall window)?
   - Higher compulsion (time pressure, benefit statement)?
   - Language preference matching?

4. **Implement in `_compose_recall_reminder()`**:

```python
def _compose_recall_reminder(self, category, merchant, trigger, customer):
    # Current implementation
    # → Identify weakness (e.g., low specificity on why NOW)
    # → Add real recall window calculation
    # → Reference patient's previous visit date
    # → Highlight benefit of timely recall
```

5. **Re-test**:

```bash
python judge_simulator.py
```

---

## Testing Workflow

### Before Each Commit

```bash
# 1. Lint/format (if using pylint)
pylint vera/*.py app.py

# 2. Run local tests
python test_harness.py --verbose

# 3. Generate test data
python generate_test_contexts.py

# 4. Start bot
python app.py &

# 5. Run judge
python judge_simulator.py

# 6. Check scores
# (should be 40+/50)
```

### After Significant Changes

```bash
# 1. Full test suite
python test_harness.py

# 2. Judge full run
python judge_simulator.py

# 3. Manual spot-check
# (test a few cases manually)

# 4. Review logs
# (check for warnings/errors)
```

---

## Code Style

### Python

- **Formatting**: 2-space indentation, 80-char lines
- **Naming**: snake_case for functions/vars, PascalCase for classes
- **Docstrings**: Use triple quotes, include type hints where possible

```python
def compose(self, category: str, merchant: Dict[str, Any], 
            trigger: Dict[str, Any], customer: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Compose a message for the given context.
    
    Args:
        category: Business category (dentists, salons, etc.)
        merchant: Merchant context with identity, performance, offers
        trigger: Event trigger with kind, payload, suppression_key
        customer: Optional customer context
    
    Returns:
        Dict with message, cta, send_as, suppression_key, rationale, scores
    """
```

### JSON/API

- Consistent field names (snake_case)
- ISO 8601 timestamps with 'Z' suffix
- Null-safe responses (use empty dict/list, not null)

---

## Debugging Tips

### Debug Composition for a Specific Merchant

```python
from vera.context_store import get_context_store
from vera.composer import compose
import json

store = get_context_store()

# Get all contexts for merchant
merchant = store.get_context("merchant", "m_001_drmeera")
trigger = store.get_context("trigger", "trg_001_research")

# Compose
result = compose("dentists", merchant, trigger)

# Inspect
print(json.dumps(result, indent=2))
print(f"Rationale: {result['rationale']}")
print(f"Scores: {result['scores']}")
```

### Trace Context Store State

```python
from vera.context_store import get_context_store

store = get_context_store()

# Health check
print(store.get_health())

# View all merchants
merchants = store.get_all_contexts("merchant")
for merchant_id, data in merchants.items():
    print(f"{merchant_id}: {data['identity']['name']}")

# Get specific context
merchant_ctx = store.get_context("merchant", "m_001_drmeera")
print(f"CTR: {merchant_ctx['performance']['ctr']}")
print(f"Offers: {[o['title'] for o in merchant_ctx['offers']]}")
```

### Enable Verbose Logging

```python
# In app.py
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Log within handlers
logger.debug(f"Received context: {data}")
logger.info(f"Stored {len(replies)} messages")
logger.error(f"Failed to compose: {e}")
```

---

## Performance Optimization

### Caching

If composition takes >100ms, consider caching:

```python
from functools import lru_cache

@lru_cache(maxsize=1000)
def get_category_rules(category: str):
    # Cache category rules
    return CATEGORY_RULES.get(category, {})
```

### Batch Processing

For multiple merchants:

```python
# Instead of composing one-by-one:
results = []
for merchant_id in merchant_ids:
    merchant = store.get_context("merchant", merchant_id)
    trigger = store.get_context("trigger", trigger_id)
    result = compose(category, merchant, trigger)
    results.append(result)

# Use thread pool for I/O-bound work (if Redis backend)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(compose_task, contexts))
```

---

## Scaling Considerations

### Current Limits
- **Single instance**: ~10K merchants/sec
- **State**: In-memory (1-10 MB per 1K merchants)
- **Composition time**: <100ms per message

### To Scale Beyond 10K Merchants

1. **Add Redis backend**:
   - Replace ContextStore with redis.Redis()
   - Trade-off: Slightly higher latency (±10ms)

2. **Horizontal scaling**:
   - Deploy N bot instances behind load balancer
   - All pull state from Redis

3. **Example setup**:
   ```
   Load Balancer (nginx)
       ├─ Bot 1 (Gunicorn 4 workers)
       ├─ Bot 2 (Gunicorn 4 workers)
       └─ Bot 3 (Gunicorn 4 workers)
              ↓
            Redis
   ```

---

## Future Enhancements

### Phase 2: A/B Testing
- Store multiple templates per trigger
- Route by feature flag or merchant segment
- Compare engagement rates

### Phase 3: Feedback Loop
- Collect merchant reply rates
- Retrain composition logic based on feedback
- Reward high-engagement patterns

### Phase 4: Multi-Channel
- SMS + Email + In-app messages
- Channel-specific templates
- Cross-channel suppression

### Phase 5: Advanced Personalization
- Merchant engagement profile
- Time-of-day optimization
- Language detection + dynamic code-mixing

---

## Release Checklist

Before submitting a new version:

- [ ] All tests pass (`test_harness.py`)
- [ ] Judge scores 45+/50
- [ ] No breaking API changes
- [ ] Documentation updated (README, ARCHITECTURE, SCORING_GUIDE)
- [ ] Code reviewed for edge cases
- [ ] Performance validated (<30s timeout)
- [ ] Logging checks pass
- [ ] Docker image builds and runs
- [ ] Environment variables documented
- [ ] Scaling strategy documented

---

## Resources

- **Challenge brief**: Full product & context
- **Case studies**: 10 scored examples (learn from winners)
- **API reference**: Request/response formats
- **Judge simulator**: Official test harness

---

**Questions?** Read the core files: `ARCHITECTURE.md` → `composer.py` → `context_store.py`
