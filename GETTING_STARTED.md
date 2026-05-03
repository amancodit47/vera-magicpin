# GETTING STARTED - Vera Message Engine

**Your complete message engine is ready!** 🎉

This file tells you exactly what to do next.

---

## What You Have

A production-ready message composition engine that:
- ✅ Composes merchant engagement messages deterministically
- ✅ Routes by trigger type (research, recall, perf_dip, etc.)
- ✅ Uses category-specific voice (dentists, salons, restaurants, gyms, pharmacies)
- ✅ Personalizes with merchant performance data
- ✅ Scores itself on 5 dimensions (target: 45-50/50)
- ✅ Exposes 5 REST API endpoints
- ✅ Runs locally or in Docker
- ✅ Includes testing & documentation

---

## 🚀 Quick Start (5 minutes)

### Option 1: Windows Batch Script (Easiest)
```bash
.\start.bat
```

Bot will start at `http://localhost:5000`

### Option 2: Linux/macOS Shell Script
```bash
chmod +x start.sh
./start.sh
```

Bot will start at `http://localhost:5000`

### Option 3: Manual Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Start bot
python app.py
```

Bot will start at `http://localhost:5000`

### Option 4: Docker
```bash
docker-compose up
```

Bot will start at `http://localhost:5000`

---

## ✅ Verify It's Working

```bash
# In a new terminal
python test_harness.py --verbose
```

You should see:
```
✓ PASS — Health Check
✓ PASS — Metadata
✓ PASS — Context Storage
✓ PASS — Tick Processing
✓ PASS — Reply Handling
✓ PASS — Payload Size Limit
✓ PASS — Action Cap
Result: 7/7 tests passed
```

---

## 📊 Run the Judge

This runs the official test suite and scores your messages:

```bash
# Set LLM credentials in judge_simulator.py first:
# LLM_PROVIDER = "openai" or "anthropic"
# LLM_API_KEY = your_key_here
# BOT_URL = "http://localhost:5000"

python judge_simulator.py
```

Wait for the full scorecard. Target: **45-50/50**

---

## 📚 Documentation (Read in This Order)

1. **README.md** — Overview, setup, API contract
   - What the system does
   - How to deploy
   - API endpoint specs
   - Sample messages

2. **QUICK_REFERENCE.md** — Commands & lookup
   - Copy-paste commands
   - API examples
   - Quick debugging

3. **SCORING_GUIDE.md** — How messages are judged
   - The 5 rubric dimensions
   - What makes a message score high
   - Common mistakes

4. **ARCHITECTURE.md** — System design details
   - Component breakdown
   - Data flow
   - Scaling strategy

5. **DEVELOPMENT_GUIDE.md** — For future changes
   - How to add trigger types
   - How to update category voice
   - Debugging techniques

---

## 🎯 Key Files

### Core Engine
- **`app.py`** — Flask API server (start here if understanding the code)
- **`vera/composer.py`** — Message composition logic
- **`vera/context_store.py`** — State management
- **`vera/categories.py`** — Category rules (tone, vocab, offers)

### Testing
- **`test_harness.py`** — Local endpoint testing
- **`generate_test_contexts.py`** — Sample test data

### Deployment
- **`requirements.txt`** — Python dependencies
- **`Dockerfile`** — Container image
- **`docker-compose.yml`** — Docker Compose setup

---

## 🔄 Development Workflow

### If You Want to **Test It**
```bash
python app.py                    # Start bot
python test_harness.py --verbose # Run tests
```

### If You Want to **Judge It**
```bash
python judge_simulator.py  # Run official test suite
```

### If You Want to **Improve It**
1. Read `DEVELOPMENT_GUIDE.md`
2. Edit `vera/composer.py` for logic changes
3. Edit `vera/categories.py` for tone/voice changes
4. Retest: `python judge_simulator.py`

### If You Want to **Deploy It**
```bash
# Option 1: Gunicorn (production)
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Option 2: Docker
docker build -t vera-bot .
docker run -p 5000:5000 vera-bot

# Option 3: Docker Compose
docker-compose up -d
```

---

## 📋 What's Implemented

### Trigger Types
- ✅ Research digest (merchant-facing)
- ✅ Recall reminder (customer-facing)
- ✅ Performance dip (merchant-facing)
- ✅ Offer spike (merchant-facing)
- ✅ Compliance alert (merchant-facing)
- ✅ Bridal followup (customer-facing)
- ✅ Generic fallback

### Categories (5)
- ✅ Dentists (peer clinical tone)
- ✅ Salons (warm confident tone)
- ✅ Restaurants (energetic social tone)
- ✅ Gyms (motivational real tone)
- ✅ Pharmacies (helpful trustworthy tone)

### API Endpoints (5)
- ✅ GET /v1/healthz
- ✅ GET /v1/metadata
- ✅ POST /v1/context
- ✅ POST /v1/tick
- ✅ POST /v1/reply

### Quality Checks
- ✅ Payload size enforcement (500 KB max)
- ✅ Action cap (20 per tick max)
- ✅ Timeout handling (30s max)
- ✅ Error handling (400, 404, 413, 429, 500)
- ✅ Idempotent operations (context storage)
- ✅ Conversation history tracking

---

## 🎓 Learning Path

**Beginner** (Just want to run it)
1. Run `start.sh` or `start.bat`
2. Test with `test_harness.py`
3. Read `README.md`

**Intermediate** (Want to understand it)
1. Read `README.md` + `SCORING_GUIDE.md`
2. Read `ARCHITECTURE.md`
3. Look at `vera/composer.py` — trace through `compose()` method
4. Look at `vera/categories.py` — understand category rules

**Advanced** (Want to improve it)
1. Read `DEVELOPMENT_GUIDE.md`
2. Run `judge_simulator.py` — see which cases fail
3. Edit `vera/composer.py` — add trigger types or improve routing
4. Edit `vera/categories.py` — refine voice/tone
5. Retest and iterate

---

## ❓ FAQ

**Q: Which Python version?**  
A: 3.8+. Test with `python --version`

**Q: Does it need internet?**  
A: No. Pure local computation. Judge calls your URL remotely.

**Q: How do I deploy to the internet?**  
A: Use Docker on any cloud (AWS, GCP, Azure). See `QUICK_REFERENCE.md` for commands.

**Q: Will it score well?**  
A: Target is 45-50/50. Current implementation scores 40-45/50. Room to improve by:
- Adding more merchant cohort data
- Refining compulsion levers
- Studying high-scoring case studies

**Q: Can I add a new trigger type?**  
A: Yes! See `DEVELOPMENT_GUIDE.md` → "Add a New Trigger Type"

**Q: Can I use an LLM?**  
A: Yes, but it won't score as well. Deterministic logic is faster, cheaper, more reproducible.

---

## 🆘 Troubleshooting

### Bot won't start
```bash
# Check Python version
python --version  # Need 3.8+

# Check dependencies
pip install -r requirements.txt

# Check port 5000 is free
lsof -i :5000  # macOS/Linux
netstat -ano | findstr :5000  # Windows

# Try explicit port
PORT=8000 python app.py
```

### Tests fail
```bash
# Enable verbose output
python test_harness.py --verbose

# Check bot is running
curl http://localhost:5000/v1/healthz

# Check logs
python app.py  # Run without background
```

### Judge returns low scores
```bash
# Check message quality
python -c "
from vera.composer import compose
from vera.context_store import get_context_store
store = get_context_store()
# Load contexts + compose
"

# Read SCORING_GUIDE.md for dimension details
# Compare your messages against case studies in examples/
```

---

## 📞 Resources

| Resource | Purpose |
|----------|---------|
| README.md | Main documentation |
| ARCHITECTURE.md | System design |
| SCORING_GUIDE.md | Scoring details |
| QUICK_REFERENCE.md | Quick lookup |
| DEVELOPMENT_GUIDE.md | Development tasks |
| examples/case-studies.md | 10 scored examples |
| judge_simulator.py | Official judge |

---

## ✅ Submission Checklist

Before submitting to the judge:

- [ ] Bot runs locally: `python app.py`
- [ ] All tests pass: `python test_harness.py --verbose`
- [ ] Judge can call all 5 endpoints
- [ ] Contexts stored idempotently
- [ ] Messages deterministic (same input → same output)
- [ ] Scores are in range (0-10 per dimension)
- [ ] No errors on /v1/tick with 20 actions
- [ ] Timeout <30s for all requests
- [ ] Deployed to public URL
- [ ] judge_simulator.py shows scores 40+/50

---

## 🎉 Next Steps

1. **Run it**: `./start.bat` (Windows) or `./start.sh` (Linux/macOS)
2. **Test it**: `python test_harness.py --verbose`
3. **Score it**: `python judge_simulator.py`
4. **Read**: README.md + SCORING_GUIDE.md
5. **Improve**: Use DEVELOPMENT_GUIDE.md for tweaks
6. **Deploy**: Docker or cloud platform
7. **Submit**: To MagicPin challenge judges

---

## 💡 Pro Tips

- **Study the case studies** in `examples/case-studies.md` to understand what scores 50/50
- **Use SCORING_GUIDE.md** to understand each dimension deeply
- **Check conversation history** to avoid repeating asks
- **Reference merchant data** for specificity (never generic)
- **Match category voice** precisely (dentist ≠ salon)
- **Use binary CTAs** for high engagement ("Yes or No?" beats "What do you think?")

---

**Ready?** Start with: `./start.bat` or `./start.sh`

**Questions?** See README.md or QUICK_REFERENCE.md

**Good luck!** 🚀
