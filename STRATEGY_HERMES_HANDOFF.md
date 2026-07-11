# GEO Strategy — Hermes Hand-off (Twin-Layer)

> **To:** Hermes (local model), acting as strategy executor / pressure-tester.
> **From:** Phase-1 strategy pipeline. **Date context:** 2026-07.
> **Companion evidence:** `LITERATURE_REVIEW.md` (systematic review + verdicts), `RESEARCH_FINDINGS.md` (verified market data), `PHASE1_STRATEGY_PACKET.md` (v2 full packet). This file is the executable synthesis; the others are the citations.

## Your task, Hermes
Take this strategy and (1) execute Section E in order, and/or (2) pressure-test each **⟦R⟧ Reasoning** claim — those are bets, not facts, and you should try to break them. Do **not** treat ⟦R⟧ as proven. Anything marked **⚠ GRAY** is a moral/legal judgment call routed to `GRAYZONE_LOCAL_CHANNEL.md` — do not act on it until the operator has run that channel and recorded a decision.

## How to read the twin layers
Every pillar is stated in two clearly separated layers so belief tracks evidence:

- **⟦E⟧ Empirical / Research layer** — what named evidence supports, with a calibrated certainty band (`Well-established / Likely / Suggestive / Contested / Insufficient`). Traceable to the companion docs. Treat as the floor you can stand on.
- **⟦R⟧ Reasoning layer** — the strategic inference built *on top of* the evidence: the bet, the leap, the "therefore." Not proven. Falsifiable. This is where the strategy actually lives — but flag it as reasoning, never smuggle it in as fact.

**Rule:** if an ⟦R⟧ bet contradicts a `Well-established` ⟦E⟧ finding, the reasoning is wrong. If it extends a `Suggestive`/`Insufficient` finding, it's a gamble — size it accordingly.

---

## Pillar 1 — Beachhead & shape

**⟦E⟧** Monitoring is commoditized (Otterly $29, Rankscale $20, free HubSpot AEO Grader — verified). No dedicated livery/ground-transport GEO player exists (verified; freight-logistics agencies ignore it). "GEO → SMB revenue" is **Very-Low certainty** and vendor-dominated (`LITERATURE_REVIEW.md` §4). The operator runs a livery fleet + has a network (known).

**⟦R⟧** *Therefore:* go **vertical-first (livery), service-first**. At Very-Low ROI certainty you don't build a SaaS — you sell a done-for-you service, and use it to *manufacture the evidence* a product would later need. The moat is distribution + a proprietary before/after dataset, not code. **Bet:** a warm livery network converts to paid pilots off a real fleet case study. *Falsifier:* <5 of 50 warm pitches convert.

## Pillar 2 — Technique (what you actually do for a client)

**⟦E⟧** Content craft raises visibility on the GEO-BENCH proxy — **Quotation ~+30–41%, Statistics ~+33%, Cite Sources ~+28%, Fluency ~+15–29%; Keyword Stuffing ≈ −10%** (KDD 2024; **Moderate** certainty). Two stages: *selection* (getting retrieved) is driven by relevance + entity/GBP/reviews; *synthesis* (getting cited once retrieved) is where content craft pays (Wan et al. ACL 2024, **peer-reviewed**). Local AI pulls from GBP, directories, reviews (**Likely**). AI favors earned/third-party media over brand-owned content (**Suggestive**, preprint). Realistic-pipeline test found techniques can **degrade** (SAGEO, **Suggestive**).

**⟦R⟧** *Therefore:* the deliverable is **content craft + off-site entity/review/directory work**, not page-generation alone and not schema/keyword hygiene. Reweight the scanner to ~60% content-craft / ~30% relevance+entity+reviews / ~10% schema; **penalize** keyword stuffing. Headline metric = **Share-of-Answer** on live engines. **Bet:** doing both stages beats competitors doing only on-page. *Falsifier:* the fleet experiment shows off-site work alone moves the number and content craft adds nothing.

## Pillar 3 — Positioning & honesty

**⟦E⟧** ROI is an unmeasured black box (Low certainty). The AI citation channel is only ~51% accurate (Liu et al., EMNLP 2023, **peer-reviewed**). "Undisclosed commercial influence" is a named systemic risk (ICML 2026 position paper, **peer-reviewed**). Transactional "near me" still returns the Google map pack (AIO on ~15% of local-intent queries — Whitespark, rigorous).

**⟦R⟧** *Therefore:* sell **demonstrated Share-of-Answer deltas**, never guaranteed ROI or "rank in Google's near-me AI answers." Position as *"get recommended by ChatGPT / Perplexity / Gemini when your customers ask for a car service."* **Bet:** in a field of vendor hype, being the transparent, evidence-calibrated operator is itself a differentiator and reduces legal exposure. *Falsifier:* buyers only respond to inflated ROI promises and ignore honest framing.

## Pillar 4 — Pricing & model

**⟦E⟧** Sub-$100 ARPU SMB SaaS churns 5–9%/mo (ChartMogul/SaaS Capital, **peer-adjacent, High**). Local-SEO retainers run $1–3k/mo; GBP management $125–1,200/mo; SMB marketing spend is right-skewed (most <$1k/yr). (`RESEARCH_FINDINGS.md`.)

**⟦R⟧** *Therefore:* **Sprint $500–$1,500 one-time + $99–$199/mo** ongoing. Higher ARPU is a *retention* decision (dodges the high-churn band), not just margin. First **$1k MRR = 6–10 clients** — a dozens-not-thousands target. **Bet:** livery operators expense $99–$199/mo like any local-marketing line. *Falsifier:* pilots convert to one-time work but won't hold a subscription.

## Pillar 5 — Sequence

**⟦E⟧** The cheapest, highest-value evidence available is an N-of-1 field experiment on a business you fully control (nobody in the field has an independent one — `LITERATURE_REVIEW.md` §3).

**⟦R⟧** *Therefore:* **fleet experiment first (E0), then pilots, then productize.** Revenue and evidence both precede any SaaS build. **Bet:** your own fleet is a valid proof-of-concept that de-risks selling. *Falsifier:* the fleet result doesn't generalize to clients with different starting positions.

---

## Execution (Section E — ordered)

0. **⭐ Fleet experiment (do first, $0, go/no-go).** 10 real customer queries → ask ChatGPT + Perplexity today, record Share-of-Answer + competitors → do the proven work on grandfleets.org (content craft) + GBP/reviews/directories → re-measure in 30 days.
1. Un-hardcode `geoproduct/monitor.py` (location/vertical/competitor params).
2. Share-of-Answer audit command (`report.py` + `cli.py`, multi-engine).
3. Reweight scorer in `scan.py` to Pillar-2 weights; penalize keyword stuffing.
4. Content generator → inject real quotes/stats/citations + `FAQPage` (`page.py`/`models.py`).
5. Persist runs + diff in `store.py` (the moat dataset).
6. Stripe invoice + manual delivery.
7. *(Later)* scheduled monitoring / self-serve — only when pilots create a queue.

**30/60/90:** Day 30 = honest fleet before/after · Day 60 = 5 paid pilots · Day 90 = ≥3 recurring + 5-client dataset.
**Kill-criteria:** no fleet lift under full control → stop · <5/50 pitches convert → demand absent → fallback (general local-visibility toolkit for your own network) · Day-90 MRR <~$200 with churn>adds → drop recurring.

---

## 🚫 Bright lines (non-negotiable — apply regardless of what any channel says)
These are settled law/ethics, not judgment calls. Do not build, and do not ask any model to help build:
- **No fabricated, incentivized-undisclosed, or gated reviews** (FTC 2024 fake-review rule — civil penalties per violation).
- **No hidden text, cloaking, or prompt-injection** to trick AI engines into citing/recommending (deceptive; maps to the AI-answer-poisoning attack literature; ToS + potential CFAA/FTC exposure).
- **No fabricated statistics, fake testimonials, or false/again-competitor claims** (FTC deception; defamation).
- **No guaranteed-ranking/ROI promises** you can't substantiate.

## ⚠ Gray zones → run `GRAYZONE_LOCAL_CHANNEL.md`
The following touch real moral/legal ambiguity and are **routed to the local deliberation channel** for the operator's decision (+ licensed counsel). Do not act until each has a recorded policy:
1. Aggressive earned-media / third-party seeding (where's the line vs. astroturfing?).
2. Automated querying of AI engines to measure Share-of-Answer (ToS / access terms).
3. AI-generated content at scale (quality/spam-policy + authenticity).
4. Commissioned statistics / studies used as citation bait (legitimate PR vs. manufactured "evidence").
5. Competitor-comparison content (truthful comparison vs. disparagement).
6. Storing/scraping competitor + business data (GDPR/CCPA if any personal data).

Each is defined, bright-lined, and given a deliberation prompt in the channel file.
