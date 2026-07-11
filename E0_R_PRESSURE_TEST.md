# E0 — ⟦R⟧ Pressure-Test Results

> Methodology: Each ⟦R⟧ claim from `STRATEGY_HERMES_HANDOFF.md` is interrogated. A claim is **BROKEN** if the evidence or logic fails under stress. **SOFT** = plausible but has a hidden assumption or weak spot that the strategy doesn't address.

---

## Pillar 1 — Beachhead & shape

### ⟦R1⟧ "go vertical-first (livery), service-first"

**Verdict: SOFT — TAM and effort-reward ratio unexamined.**

The strategy argues: Very-Low ROI certainty → don't build SaaS → sell service. That's logically sound *directionally*. But:

- **TAM problem.** "Livery operators" is a narrow vertical. How many owner-operators/small fleets exist in the operator's warm network? The strategy says "pitch 30-50 operators." If the network is actually 15 people, the entire go-to-market collapses — you'd need 33% conversion just to hit the 5-pilot target.
- **Effort/reward.** At $99-199/mo, 10 clients = $1-2k MRR. That's a side gig, not a business. The 90-day target of "$1k MRR" is below minimum wage for the hours a done-for-you service requires. The strategy frames this as "dozens-not-thousands" — but even "dozens" (say 36 × $199 = $7.2k) is barely break-even for a solo operator's time if each client requires monthly GBP/review/content work.
- **Hidden assumption:** The operator's time is free/abundant. Running a fleet AND a GEO service business is two jobs. Which one gets deprioritized when they conflict?

The falsifier (<5/50 convert) tests demand but not sustainability.

### ⟦R1b⟧ "sell a done-for-you service and use it to manufacture the evidence"

**Verdict: SOFT — the N is too small for a moat.**

The strategy says "the dataset is the moat." But:
- 5-10 clients = 5-10 before/after data points over 30-60 days. Any competitor could replicate this experiment in 30 days for $0.
- A moat requires either scale (hundreds+ of data points that produce a statistical advantage) or uniqueness (proprietary access nobody else can get). 5 local livery operators have neither.
- The *real* moat, if any, is distribution — the warm livery network. But the strategy ranks dataset #1 and distribution #2 (C3). That's backwards: the network is the actual moat at this scale; the dataset is a byproduct.

### ⟦R1c⟧ "moat is distribution + a proprietary before/after dataset, not code"

**Verdict: BROKEN — ranking inverted; dataset is not a moat at N<50.**

- Dataset-as-moat requires scale the strategy explicitly avoids ("dozens-not-thousands").
- Distribution is the real differentiator — but it's specific to the operator's personal network. If the operator leaves, the business has no asset.
- "Code is copyable in a weekend" is true — but that also means any motivated livery operator with a nephew who codes can replicate the entire service for free. The strategy conflates "the scanner is copyable" with "the service is uncopiable" — the service IS the scanner + content generation + monitoring. All three are copyable.

### ⟦R1d⟧ "a warm livery network converts to paid pilots off a real fleet case study"

**Verdict: SOFT — assumes the case study will be compelling enough.**

The strategy's own falsifier (<5/50 convert) is the right test. But:
- What if the fleet experiment produces "0/10 → 2/10"? That's an honest lift but not compelling. The strategy doesn't define "what result is good enough to sell."
- The case study format matters. A before/after that says "we went from 30/100 to 55/100 on our scanner score" means nothing to a livery operator. "We went from not appearing to appearing in 2/10 AI answers" might also mean nothing. The strategy doesn't operationalize "compelling case study" into a concrete number.

---

## Pillar 2 — Technique

### ⟦R2⟧ "deliverable is content craft + off-site entity/review/directory work"

**Verdict: SOUND — evidence supports this direction.**

The two-stage model (selection → synthesis) from Wan et al. is peer-reviewed. Content craft levers have measured effect sizes. Off-site signals (GBP, reviews, directories) are evidenced for local queries.

**Hidden risk:** "Off-site work" for a client requires their cooperation — GBP access, review responses, directory logins. The strategy treats this as "done-for-you" but the client must still provide credentials and approve content. This is high-touch and doesn't scale well.

### ⟦R2b⟧ "Reweight scanner to ~60% content-craft / ~30% relevance+entity+reviews / ~10% schema"

**Verdict: BROKEN — weights are fabricated; no empirical basis.**

The strategy derives these weights from... nothing. The evidence says:
- Content craft levers: +13-41% effect sizes (on proxy metric)
- Off-site entity/review: Likely matters (local studies)
- Schema: Modest direct effect

But there is **zero** evidence for the 60/30/10 ratio. The strategy itself says "if off-site work dominates, content generation is marginal" (Section B, wrong-if). If the optimal split is actually 30/60/10, the current weights would misallocate 50% of the scoring signal.

**The correct approach:** Don't pick weights a priori. Start with equal weights, run the fleet experiment, and let the before/after data tell you which factors actually moved. The scanner should be reweighted *after* E0, not before.

### ⟦R2c⟧ "Headline metric = Share-of-Answer on live engines"

**Verdict: SOUND direction, but BLOCKED by GRAY #2.**

Share-of-Answer is the right metric — it's honest, measurable, and maps to the outcome. But:
- **GRAY ZONE #2:** Automating Share-of-Answer measurement at any scale requires querying ChatGPT/Perplexity/Gemini programmatically. The consumer UI ToS may prohibit this. Official APIs may be expensive for multi-engine measurement. Until the gray zone channel decides a policy for automated measurement, Share-of-Answer measurement is manual and unscalable.
- **Statistical noise:** N=10 queries is too small for a reliable delta. Going from 0/10 to 1/10 is a 100% relative improvement with p≈1.0. The strategy needs 20-30 queries minimum for any claim of improvement.

### ⟦R2d⟧ "doing both stages beats competitors doing only on-page"

**Verdict: SOFT — unproven interaction effect.**

No study tests "content craft + off-site entity work" vs. "content craft alone." The strategy compounds two independently-supported effects and assumes additivity. They could be:
- Additive (best case)
- Sub-additive (diminishing returns — the off-site work gets you into the candidate set, but content craft doesn't add further lift within it)
- Interactive (the off-site signals might crowd out the on-page signals in the model's attention)

The fleet experiment should ideally test these separately: content-only → measure → add off-site → measure, to isolate which lever matters.

---

## Pillar 3 — Positioning & honesty

### ⟦R3⟧ "sell demonstrated Share-of-Answer deltas, never guaranteed ROI"

**Verdict: SOUND — but the falsifier is the real risk.**

The ICML position paper, FTC rules, and basic ethics all support honest positioning. The strategy correctly identifies the legal exposure of ROI promises.

**The falsifier is the killer:** "buyers only respond to inflated ROI promises and ignore honest framing." In a market saturated with vendors claiming "10x your AI visibility!" or "get cited by ChatGPT!", the honest operator may be invisible. The strategy bets that transparency is a differentiator — but that's a bet about buyer sophistication, not about GEO efficacy.

### ⟦R3b⟧ "transparent, evidence-calibrated operator is a differentiator"

**Verdict: BROKEN — no evidence buyers value this.**

This is a normative claim ("buyers should prefer honesty") masquerading as a strategic one ("buyers will choose honesty over inflated promises"). There is no market evidence that SMB/livery operators:
- Understand the difference between calibrated and inflated claims
- Would pay for "we increased from 0/10 to 3/10 in AI answers" vs. a competitor promising "dominate AI search!"
- Care about the ICML position paper's disclosure argument

The strategy's own literature review shows the field is dominated by vendor hype — which suggests the market *rewards* hype, not penalizes it. The honest operator may win on ethics and lose on revenue.

---

## Pillar 4 — Pricing & model

### ⟦R4⟧ "Sprint $500-$1,500 one-time + $99-$199/mo ongoing"

**Verdict: SOFT — reasonable pricing but sustainability unclear.**

- The pricing sits under local-SEO retainers ($1-3k/mo) and above commodity monitoring tools ($20-39/mo). That's the right band.
- But: the strategy says $199/mo is "higher ARPU that dodges the high-churn band." The evidence says churn is 5-9%/mo for sub-$100 ARPU SaaS. At $199/mo you're barely over the cliff, not safely on the plateau. SeedLegals/ChartMogul data typically shows churn drops meaningfully above $500-1k/mo, not at $199.
- **The one-time Sprint + recurring model has a self-cannibalization risk:** if the Sprint delivers real results in 30 days, why would the client keep paying $199/mo? The strategy claims "ongoing monitoring + monthly optimization" but the client may see the one-time Sprint as "fixed."

### ⟦R4b⟧ "First $1k MRR = 6-10 clients"

**Verdict: SOUND — math checks out, but timeline is aggressive.**

6 × $199 = $1,194. 10 × $99 = $990. Math works. But:
- Converting from cold/warm to recurring in 90 days (per the 30/60/90 plan) requires: Day 0-30 (fleet experiment) → Day 30-60 (pitch 50, convert 5) → Day 60-90 (deliver 5, convert 3+ to recurring).
- This timeline assumes zero delays. If the fleet experiment shows mixed results, the pitch script needs revision. If operators take 2 weeks to decide, you miss the 90-day window.

### ⟦R4d⟧ "livery operators expense $99-$199/mo like any local-marketing line"

**Verdict: SOFT — assumes operators already have a marketing budget.**

The strategy says "SMB marketing spend is right-skewed (most <$1k/yr)." If most operators spend <$1k/yr on ALL marketing, asking for $99-199/mo ($1,188-2,388/yr) is asking them to 2-3x their total marketing spend — on a single, unproven channel. The "like any local-marketing line" framing hides that most livery operators may not have *any* marketing line beyond their website and word of mouth.

---

## Pillar 5 — Sequence

### ⟦R5⟧ "fleet experiment first (E0), then pilots, then productize"

**Verdict: SOUND — this is the strongest claim in the strategy.**

Testing on your own asset before selling is the correct sequence. The strategy correctly identifies that:
- Nobody has an independent field experiment (Lit Review §3)
- Running one yourself is the cheapest way to de-risk
- A null result saves you from building on a false premise

**One gap:** The strategy doesn't specify what a "successful" fleet experiment looks like numerically. "Documented before/after, positive or negative" is too vague. Without a predefined success threshold, there's a risk of post-hoc rationalization ("well, 1/10 is better than 0/10, let's proceed").

### ⟦R5b⟧ "your own fleet is a valid proof-of-concept that de-risks selling"

**Verdict: BROKEN — grandfleets.org is not representative of client sites.**

This is the most immediately testable broken claim:
- **grandfleets.org is a React SPA dispatch dashboard**, not a business marketing site. It has no /about, /contact, /services, /faq pages. It has no crawlable internal links. It has no content to optimize beyond the H1.
- **Client livery operators typically have WordPress/Wix/Squarespace marketing sites** with actual content pages, blog posts, and some existing SEO. The structural difference means: (a) optimization techniques that work on a WordPress site (adding pages, editing content, plugging in schema) are different from what would work on a SPA; (b) the baseline is different — a WordPress site with some SEO might already appear in 2-3/10 queries, making the delta harder to measure.
- **The fleet experiment IS still valid** — but only if you build actual marketing pages on grandfleets.org (or a subdomain like grandfleets.org/marketing/). Optimizing the dispatch dashboard won't test the content craft levers because there's no content to craft. The experiment must first ADD content pages to the site, then optimize them.

---

## Summary: Claims broken or soft

| Claim | Status | Core Issue |
|---|---|---|
| ⟦R1b⟧ Dataset as moat | SOFT | N=5-10 is trivially replicable |
| ⟦R1c⟧ Moat ranking | BROKEN | Dataset ranked #1, distribution #2 — should be inverted |
| ⟦R2b⟧ 60/30/10 weights | BROKEN | Arbitrary — no empirical basis; defer until after E0 |
| ⟦R2d⟧ Both stages > one stage | SOFT | Interaction effect unproven |
| ⟦R3b⟧ Honesty as differentiator | BROKEN | No evidence buyers choose calibrated claims over hype |
| ⟦R4⟧ $199 dodges churn band | SOFT | Barely over the cliff; churn drops meaningfully at $500+ |
| ⟦R4d⟧ Operators expense $99-199/mo | SOFT | Most spend <$1k/yr total on marketing |
| ⟦R5b⟧ Fleet as proof-of-concept | BROKEN | grandfleets.org is a SPA dashboard, not representative of client marketing sites |

## Actionable fixes from pressure-test

1. **Invert moat ranking (⟦R1c⟧):** Distribution #1, dataset #2. Rewrite C3 in packet.
2. **Don't preset scanner weights (⟦R2b⟧):** Start equal. Let fleet experiment data determine weights.
3. **Build marketing pages on grandfleets.org first (⟦R5b⟧):** Before the 10-query baseline, add actual /about, /services, /faq pages. The dispatch dashboard is the wrong asset to optimize.
4. **Define success threshold for fleet experiment:** 0/10 → 0/10 = KILL. 0/10 → 1-2/10 = AMBIGUOUS (need larger query set). 0/10 → 3+/10 = GO.
5. **Acknowledge honesty-as-differentiator is untested (⟦R3b⟧):** Flag it as a bet, not a strategy pillar. The real differentiator is distribution + being first in the livery vertical.
