# Vera Scoring Guide — How Messages Are Evaluated

**Document**: Scoring Rubric & Evaluation Framework  
**Version**: 1.0.0  
**Audience**: Challenge participants + AI judges

---

## Quick Overview

Each composed message is scored on 5 dimensions, each 0-10:

| Dimension | Definition | Worst Case | Good Case | Perfect Case |
|-----------|-----------|-----------|-----------|-----------|
| **Decision Quality** | Picking the right signal | Lists all facts; no prioritization | Chooses strongest signal for now | Exactly the one signal that matters |
| **Specificity** | Using real data | "Want a discount?" | "₹299 cleaning" + "Wed 6pm" | Real numbers + dates + prices + sources |
| **Category Fit** | Tone matches business type | Wrong tone (clinical tone for salons) | Appropriate tone + vocab | Perfect register + no jarring notes |
| **Merchant Fit** | Personalization to real facts | Generic for all merchants | References actual offers/metrics | References specific performance + cohort |
| **Engagement Compulsion** | Likelihood merchant replies | Vague, no clear action | "Want this?" (yes/no) | "Should I send them ₹299 cleaning?" + urgency |

**Total Score**: 0–50  
**Good**: 40–45/50  
**Excellent**: 45–50/50

---

## Dimension 1: Decision Quality (0–10)

**Core Question**: Did you pick the RIGHT signal for THIS moment?

### Level 0–2: "Generic Noise"
- Lists multiple unrelated facts
- No clear reason why we're reaching out now
- Could apply to any merchant, any time
- Example: "Hi merchant, here are some ideas for your business today."

### Level 3–4: "Noisy Signal"
- Chose a signal, but it's weak or secondary
- Could have picked a stronger angle
- Example: "Hi doctor, you haven't posted in a while. Want to write something?"
- **Why low**: Post frequency isn't the strongest signal. Performance dip, research digest, or recall would be stronger.

### Level 5–6: "Right Signal, Weak Routing"
- Chose a valid signal, but presentation is unfocused
- Multiple angles competing for attention
- Example: "Hi doctor, your calls are down AND we have new research AND you have no recent posts."
- **Why medium**: All three are real, but we should lead with ONE.

### Level 7–8: "Clear Signal, Minor Issues"
- Strong signal, focused execution
- Minor missed personalization or weak hook
- Example: "Dr. Meera, research just dropped. JIDA study on fluoride. Want to read it?"
- **Why good**: Research is a strong signal. Only missing: specific finding + source citation.

### Level 9–10: "Perfect Signal"
- Exactly one signal that drives engagement RIGHT NOW
- Combines trigger + merchant state + category fit
- Example: "Dr. Meera, JIDA's Oct issue landed. One item relevant to your high-risk adult patients — 2,100-patient trial showed 38% caries reduction in 3-month vs 6-month recall."
- **Why perfect**: Research (trigger) + specific cohort (merchant state) + clinical evidence (category fit) = no ambiguity.

### What Judges Look For

1. **Trigger relevance**: Is the trigger the MAIN reason for messaging?
2. **Merchant state**: Does composition reflect merchant's current situation?
3. **Urgency**: Why NOW, not tomorrow or next week?
4. **No hedging**: Confident about the one signal, not tentative.

---

## Dimension 2: Specificity (0–10)

**Core Question**: Does the message use REAL numbers, REAL offers, REAL dates?

### Level 0–2: "Entirely Generic"
- No specific facts at all
- Vague language: "want a campaign?", "increase sales?"
- Example: "Hi, want to run a promotion?"

### Level 3–4: "Some Specificity"
- One or two specific facts, but not grounded
- Generic details (e.g., "offer" without price)
- Example: "Hi doctor, offer a discount to new patients?"
- **Missing**: What discount amount? New patients = how new?

### Level 5–6: "Partial Specificity"
- Some real data, but incomplete
- Mentions price but not dates, or dates but not prices
- Example: "Dr. Meera, your calls are down. Run a ₹299 cleaning offer?"
- **Why medium**: Has price, but missing context (down by how much?) and mechanic (when to run it?).

### Level 7–8: "Strong Specificity, Minor Gaps"
- Most data grounded in reality
- One or two details slightly vague
- Example: "Dr. Meera, JIDA Oct issue has research on fluoride recall. 38% improvement. Worth reading?"
- **Why good**: JIDA, October, 38% are specific. Only missing: source citation (JIDA Oct 2026 p.14) and exact finding.

### Level 9–10: "Perfect Specificity"
- Every fact is grounded
- Real numbers, real dates, real source citations
- No invented details
- Example: "Dr. Meera, JIDA's Oct 2026 issue landed. One item: 2,100-patient trial showed 3-month fluoride recall cuts caries recurrence 38% better than 6-month. Worth a 2-min read (p.14)."
- **Why perfect**: 2,100 patients, 38%, 3-month vs 6-month, JIDA Oct 2026, p.14 — all verifiable.

### Red Flags (Automatic ≤3/10)

- Made-up statistics ("90% of dentists agree...")
- Invented offers ("New limited-time 50% off")
- Vague dates ("Soon", "This month")
- Uncited claims ("Studies show...")

### What Judges Look For

1. **Numbers from merchant context**: Views, calls, CTR from performance data?
2. **Real offer catalog**: Does offer come from merchant.offers[]?
3. **Real dates**: Do dates match triggers or merchant calendar?
4. **Source attribution**: Research digest? Cite the source.
5. **Customer-specific facts**: If customer included, use their preferences, history?

---

## Dimension 3: Category Fit (0–10)

**Core Question**: Does the tone, vocabulary, and register match the business type?

### Category Profiles

#### Dentists — "Peer Clinical"
- **Tone**: Respectful, collegial, evidence-based
- **Vocab allowed**: fluoride varnish, scaling, caries, RCT, CAD/CAM, zirconia, implant
- **Vocab forbidden**: "guaranteed", "100% safe", "miracle", "best in city"
- **Emoji**: 🦷 (minimal, functional)
- **Salutation**: "Dr. {first_name}" or formal
- **Example**: "Worth a look — 2,100-patient trial. JIDA Oct 2026 p.14"

#### Salons — "Warm Confident"
- **Tone**: Aspirational, relatable, modern
- **Vocab allowed**: bridal, engagement, skin-prep, trial, threading, keratin, bleach
- **Vocab forbidden**: Clinical jargon, health claims
- **Emoji**: 💇, 💍 (appropriate, warm)
- **Salutation**: First name + owner name OK
- **Example**: "Lakshmi from Studio11. 196 days to your wedding — perfect for 30-day skin-prep."

#### Restaurants — "Energetic Social"
- **Tone**: Casual, event-driven, fun, timely
- **Vocab allowed**: IPL, festive, weekend, group order, combo, dine-in, delivery
- **Vocab forbidden**: Health claims, overclaimed health benefits
- **Emoji**: 🍽️ (celebratory)
- **Salutation**: Casual, direct
- **Example**: "IPL ended — post-hangover combo idea. 2 Pizzas @ ₹499. Run it?"

#### Gyms — "Motivational Real"
- **Tone**: Peer coach, ambitious but achievable, transparent
- **Vocab allowed**: transformation, challenge, strength, milestone, goal, cardio
- **Vocab forbidden**: "Guaranteed results", "impossible body", "lose weight fast"
- **Emoji**: 💪 (motivational)
- **Salutation**: First name, casual
- **Example**: "New Year resolution season — transformation focus. Offer trial week free?"

#### Pharmacies — "Helpful Trustworthy"
- **Tone**: Advisory, professional, supportive, clinical-light
- **Vocab allowed**: refill, chronic, compliance, wellness, preventive, consultation
- **Vocab forbidden**: "Cure", "guaranteed", "don't need doctor"
- **Emoji**: 💊 (professional)
- **Salutation**: Formal, professional
- **Example**: "Chronic refill reminder — weekly auto-order setup ready?"

### Scoring Rubric

#### Level 0–2: "Wrong Register"
- Tone completely mismatched
- Example: Dentist gets "Let's CRUSH this week! 💪" (gym tone)
- Example: Salon gets "Clinical evidence shows..." (dentist tone)

#### Level 3–4: "Tone Close, But Jarring Notes"
- Right spirit, but some vocab out of place
- Example: Dentist gets "Amazing results guaranteed!" (uses forbidden overclaim)
- Example: Salon gets "Dental-grade skin treatment" (too clinical)

#### Level 5–6: "Good Tone, Minor Slips"
- Mostly right register, one or two off notes
- Example: Gym message: "Research shows transformation possible" (slightly pedantic for tone)

#### Level 7–8: "Strong Tone, No Mistakes"
- Clear category voice, no jarring vocab
- Example: "Dr. Meera, JIDA study just out..." (clinical, collegial, right salutation)
- Example: "Lakshmi here — bridal season started..." (warm, personal, relevant)

#### Level 9–10: "Perfect Category Voice"
- Every word, phrase, emoji fits the category
- Tone unmistakable from category perspective
- Example Dentist: "Dr. Meera, JIDA's Oct issue landed. One item relevant to your high-risk adult patients — 2,100-patient trial showed 3-month fluoride recall cuts caries recurrence 38% better than 6-month. Worth a look (2-min abstract). Want me to pull it + draft 3 talking points?"
  - Clinical peer tone ✓
  - Collegial register ✓
  - Permission-based ("worth a look") ✓
  - No overclaims ✓
  - Offers follow-up help ✓

### What Judges Look For

1. **Salutation**: Appropriate level of formality?
2. **Vocab consistency**: No clinical for salons, no hype for dentists?
3. **Tone through narrative**: Does it sound like the category?
4. **Emoji usage** (if any): Appropriate and minimal?
5. **Proof style**: Evidence for dentists, lifestyle for salons, energy for restaurants?

---

## Dimension 4: Merchant Fit (0–10)

**Core Question**: Is this message SPECIFIC to THIS merchant, not generic for all merchants?

### What Makes It Merchant-Specific

- **Performance signals**: "Your calls are up 15%" vs "increase calls"
- **Offer catalog**: Reference THEIR ₹299 offer, not a generic offer
- **Customer cohort**: "Your 124 high-risk adult patients" vs "patients"
- **Conversation history**: "You wanted to focus on..." vs assumptions
- **Live metrics**: Views, CTR, directions from THEIR data
- **Business identity**: Use their name, owner name, locality

### Scoring Rubric

#### Level 0–2: "No Personalization"
- Could be sent to ANY merchant in category
- Example: "Hi, want to run a campaign?"
- Example: "Restaurants are doing well with IPL offers. Want one?"

#### Level 3–4: "Generic Personalization"
- Uses merchant name but nothing else
- Example: "Hi Dr. Meera, campaigns help grow businesses. Want to try one?"
- **Why low**: Has name but no actual merchant facts.

#### Level 5–6: "Some Merchant Context"
- Mentions 1–2 real facts, but weak integration
- Example: "Dr. Meera, your views are 2,410. Want to run a campaign?"
- **Why medium**: Has real metric but doesn't explain WHY we're reaching out about campaigns specifically.

#### Level 7–8: "Strong Merchant Fit, Minor Gaps"
- Multiple real facts, well-integrated
- Example: "Dr. Meera, your CTR is 2.1% (peer avg 3.0%). Let's improve it with..."
- **Why good**: References real metrics + benchmark. Missing: specific action plan or offer.

#### Level 9–10: "Perfect Merchant Fit"
- Every fact references THEIR business
- Facts are woven into the narrative
- Example: "Dr. Meera, your high-risk adult cohort (124 patients) would benefit from this JIDA research on 3-month fluoride recall. You currently run 6-month. Want me to draft a patient email?"
- **Why perfect**: High-risk cohort (their patient type), 124 (their count), 6-month (their current protocol).

### Red Flags

- Generic offer names ("Check out this offer!")
- Vague metrics ("You're doing well")
- Assumptions not grounded in context ("Your customers probably want...")
- Not using actual offer from merchant.offers[]

### What Judges Look For

1. **Performance data**: Does message reference THEIR views/calls/CTR?
2. **Offers**: Is the offer FROM their catalog?
3. **Merchant identity**: Use their name, owner name, city?
4. **Cohort specificity**: "Your high-risk adults" vs "patients"?
5. **Conversation history**: Do they avoid repeating asks from recent messages?

---

## Dimension 5: Engagement Compulsion (0–10)

**Core Question**: Will the merchant actually REPLY to this message?

### What Drives Replies

1. **Urgency**: Time-bound reason to act NOW
2. **Low friction**: Ask is simple, actionable, one-step
3. **Proof/Credibility**: Evidence, not hype
4. **Reciprocity**: "We'll help" not "You should do"
5. **Clear next step**: Binary choice or single action

### Anti-Patterns That Reduce Replies

- "Want to run campaigns?" (too open-ended)
- "Let me know if you're interested" (passive)
- "This could help you" (speculative)
- "Should I send you more info?" (asking for permission)
- Multiple asks in one message (confusing)

### Scoring Rubric

#### Level 0–2: "No Compelling Reason"
- Doesn't give clear reason to reply
- Example: "Hi Dr. Meera, have you thought about marketing?"
- Example: "There are new restaurant trends. Interested?"

#### Level 3–4: "Weak Compulsion"
- Some reason to reply, but soft
- Example: "Dr. Meera, JIDA published research. Want to know about it?"
- **Why low**: "Want to know" is passive. No urgency or proof.

#### Level 5–6: "Moderate Compulsion"
- Clear ask, but not time-bound or easy
- Example: "Should I send you the JIDA paper?"
- **Why medium**: Asking for permission, not taking action. Also, merchant has to respond with affirmation.

#### Level 7–8: "Strong Compulsion, Minor Friction"
- Clear ask, some urgency, but 2+ steps
- Example: "Dr. Meera, 190 people searched for 'Dental Cleaning' in your area this week. Interested in a targeted campaign?"
- **Why good**: Urgency (people searching now), specificity (190, 'Dental Cleaning'). Missing: concrete offer + binary CTA.

#### Level 9–10: "Maximum Compulsion"
- One clear reason to reply NOW
- Low-friction action (yes/no, pick one)
- Example: "Dr. Meera, 190 people in your locality searched for 'Dental Checkup' yesterday. Should I send them your ₹299 cleaning offer?"
- **Why perfect**:
  - Urgency: Yesterday, real-time demand signal
  - Proof: 190 people
  - Specificity: ₹299 (real offer)
  - Low friction: Yes or no
  - Reciprocity: "Should I send them..." (we'll do the work)

### Compulsion Levers

**Proof** — Real numbers, evidence, social proof  
Example: "38% caries reduction", "190 people searching", "JIDA Oct 2026"

**Urgency** — Time-bound, weather window, recall due  
Example: "This week", "6-month recall is due", "Wedding in 196 days"

**Reciprocity** — "We'll help", "I'll draft", "I'll pull"  
Example: "Should I send them this offer?", "Want me to pull the paper?"

**Relevance** — Merchant's actual business, not generic  
Example: "Your ₹299 offer", "Your high-risk adult cohort"

**Low Friction** — One action, not multiple  
Example: "Reply YES or NO", "Pick Wed or Thu slot", "Send it or hold?"

### What Judges Look For

1. **Binary / Single Action**: Can merchant reply with one word/number?
2. **Time Urgency**: Why NOW, not later?
3. **Proof**: Real numbers, not speculation?
4. **Reciprocity Framing**: "Should I..." vs "You should..."?
5. **No Multiple Asks**: One clear CTA, not 3 options.

### Bad Examples (Low Compulsion)

- "Interested?" (too open)
- "Want to learn more?" (passive, requires affirmation)
- "What do you think of this idea?" (open-ended)
- "Would you like to run a campaign? If yes, reply with details of your target audience" (multi-step)

### Good Examples (High Compulsion)

- "Should I send them your ₹299 offer?" (binary)
- "Wed 5 Nov 6pm or Thu 6 Nov 5pm?" (pick one)
- "Reply YES to confirm the booking" (one action)
- "Want me to draft the WhatsApp post?" (low friction, reciprocity)

---

## Putting It All Together: Sample Scorecards

### Case 1: Dr. Meera — Research Digest

**Message:**
```
Dr. Meera, JIDA's Oct issue landed. One item relevant to your high-risk adult
patients — 2,100-patient trial showed 3-month fluoride recall cuts caries
recurrence 38% better than 6-month. Worth a look (2-min abstract). Want me to
pull it + draft a patient-ed WhatsApp you can share?
```

**Scorecard:**

| Dimension | Score | Reasoning |
|-----------|-------|-----------|
| Decision Quality | 10 | Chose research digest (strongest signal), combined with merchant's specific cohort (high-risk adults). Perfect trigger routing. |
| Specificity | 10 | 2,100 patients, 38% improvement, 3-month vs 6-month, JIDA Oct 2026, 2-min read time. All verifiable. |
| Category Fit | 10 | Peer clinical tone, collegial register, evidence-based framing, no overclaims, "worth a look" (permission-based). |
| Merchant Fit | 10 | References "your high-risk adult patients" (their specific cohort), offers follow-up help (patient-ed WhatsApp). |
| Engagement Compulsion | 10 | Clear reason (new research), proof (2,100-patient trial), reciprocity ("want me to pull it"), low-friction binary CTA. |
| **Total** | **50/50** | Perfect score. |

---

### Case 2: Salon — Bridal Followup

**Message:**
```
Hi Kavya 💍 Lakshmi from Studio11 Kapra here. 196 days to your wedding —
perfect window to start the 30-day skin-prep program before serious bridal
bookings roll in. ₹2,499 covers 4 sessions + a take-home kit. Want me to block
your preferred Saturday 4pm slot for the first session next week?
```

**Scorecard:**

| Dimension | Score | Reasoning |
|-----------|-------|-----------|
| Decision Quality | 10 | Chose bridal followup (strongest signal for this customer), grounded in wedding date (196 days = skin-prep window open NOW). |
| Specificity | 10 | 196 days, 30-day program, 4 sessions, ₹2,499, take-home kit, Saturday 4pm slot, "next week". All specific. |
| Category Fit | 9 | Warm tone, aspirational language ("perfect window"), emoji use, personal touch (Lakshmi + Studio11). Minor: "take-home kit" could be more specific (what kind?). |
| Merchant Fit | 10 | References trial (Kavya did one), owner name (Lakshmi), salon name (Studio11), locality (Kapra), preferred time (Saturday 4pm). |
| Engagement Compulsion | 9 | Strong reason (skin-prep window), urgency (196 days), reciprocity ("want me to block"), low-friction (confirm yes). Minor: "next week" is slightly vague. |
| **Total** | **48/50** | Excellent. Only minor specificity gaps. |

---

### Case 3: Restaurant — Generic (Bad)

**Message:**
```
Hi Raj, want to run a campaign this week? We have a special offer for
restaurants. Let me know if you're interested.
```

**Scorecard:**

| Dimension | Score | Reasoning |
|-----------|-------|-----------|
| Decision Quality | 2 | No clear trigger. Could be sent anytime. No urgency. |
| Specificity | 1 | No numbers, no offer details, "special offer" is vague. No context about why NOW. |
| Category Fit | 4 | Tone is OK but generic. Could be for any business. No restaurant-specific elements. |
| Merchant Fit | 1 | Only personalizes with name. No reference to his offer catalog, performance, or business. |
| Engagement Compulsion | 1 | Open-ended ("want to?"), passive ("let me know"), requires merchant to define next steps. Very low reply rate. |
| **Total** | **9/50** | Failing. Generic copy. |

---

## Avoiding Common Mistakes

### Mistake 1: "Information Dump"
**Bad**: "We have research, your calls are down, you have no recent posts, and there's a new competitor. Which interests you?"
**Good**: "Your calls dipped 12% this week — post-IPL effect. Should we counter it with a combo offer?"

### Mistake 2: "Invented Specificity"
**Bad**: "Research shows 95% of your customers prefer online booking."
**Good**: "190 people searched for 'Dental Cleaning' in your area this week — let's capture them."

### Mistake 3: "Wrong Tone"
**Bad**: (Dentist) "CRUSH this week's goals! Let's GO! 💪"
**Good**: (Dentist) "Worth a look — JIDA Oct 2026 p.14"

### Mistake 4: "Too Many CTAs"
**Bad**: "Want the paper? Should I draft a post? Any ideas for the campaign?"
**Good**: "Should I send them your ₹299 offer?"

### Mistake 5: "Passive Voice"
**Bad**: "Would you like it if we sent your ₹299 offer to customers searching for cleaning?"
**Good**: "Should I send them your ₹299 cleaning offer?"

---

## Judge's Evaluation Process

1. **Parse message** → Extract tone, facts, CTA
2. **Check trigger routing** → Is the trigger the main reason?
3. **Validate specificity** → Are facts real, or invented?
4. **Match category rules** → Does tone fit?
5. **Map to merchant** → Are facts from THEIR context?
6. **Assess compulsion** → Will they reply?
7. **Score each dimension** → 0–10
8. **Sum to total** → 0–50

---

## How to Improve Your Score

### For Decision Quality
- Route triggers correctly (don't mix signals)
- Choose the one signal that should drive engagement now
- Avoid generic "business opportunity" framing

### For Specificity
- Use real numbers from context (views, calls, CTR)
- Use real dates (triggers, customer events)
- Cite sources (JIDA, research, local data)
- Quote actual offer prices

### For Category Fit
- Study the tone profiles for each category
- Use category-specific vocabulary
- Avoid taboo phrases
- Match salutation to formality level

### For Merchant Fit
- Reference their actual performance data
- Use offers from their catalog
- Name their specific customer cohorts
- Mention their actual business details

### For Engagement Compulsion
- Lead with proof (numbers, evidence)
- Create urgency (time-bound, window open now)
- Offer reciprocity ("should I...")
- Make CTA binary or single-action

---

## Edge Cases & Nuances

### When specificity conflicts with brevity
**Solution**: Prioritize specificity. A 50-word specific message scores higher than a 20-word generic one.

### When merchant has multiple strong signals
**Solution**: Choose ONE. Combine them if they're related (e.g., "Your CTR is down, and this research could help fix it"), but don't list multiple unrelated signals.

### When customer data is missing
**Solution**: Compose for merchant scope only. Don't invent customer data.

### When trigger is external (research) + merchant performance is down
**Solution**: Choose the trigger as lead signal. Mention merchant performance as supporting context.

---

## Resources

- **Challenge Brief**: Full context for business and dataset
- **Case Studies**: 10 scored examples across categories
- **API Examples**: Request/response formats
- **ARCHITECTURE.md**: System design details

---

**End of Scoring Guide**

Questions? Refer to [README.md](README.md) or [ARCHITECTURE.md](ARCHITECTURE.md).
