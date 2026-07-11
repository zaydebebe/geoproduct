# Phase 1 Strategy Packet — GEO Product (v2, evidence-grounded)

> Rebuilt after a systematic literature review (`LITERATURE_REVIEW.md`) and verified market research (`RESEARCH_FINDINGS.md`). Every strategic claim is now anchored to a calibrated evidence certainty. Claims tagged `[known]` / `[inferred]`. **The governing fact from the review:** the technical GEO effect is *Moderate*-certainty on proxy metrics; the "GEO → SMB revenue" claim is *Low/Very-Low* certainty and dominated by vendors who sell GEO tools. This packet is built to win *despite* that uncertainty, not to pretend it away.

---

## The one-paragraph thesis

Build a **done-for-you AI-visibility service for local ground-transportation / livery operators**, proven first on your own fleet. The evidence says three things that dictate the shape: (1) the *measurement* layer is commoditized ($20–39, some free — don't build it, resell it); (2) the *proven* optimization levers are content craft (quotes/statistics/citations/fluency) plus off-site earned-media/review/entity signals — **not** the schema/keyword hygiene the current scanner measures, and **not** page-generation alone; (3) nobody — not one independent study — has shown GEO produces revenue, so *demonstrated proof beats promised ROI*, and the person who can show a real before/after owns the only credible sales asset in the category. You can be that person because you operate a fleet. Prove it on Grand Fleet, sell the demonstrated outcome to your livery network, and let the accumulating before/after dataset become both the moat and the independent evidence the whole field is missing.

---

## Section 2 (decide first): vertical-first, beachhead = livery, **shape = service-first**

**Decision: vertical-first (livery), delivered as a done-for-you service that productizes later — not a SaaS sold to strangers.**

Why the evidence forces "service-first" over "product-first":
- The review rates *"GEO drives SMB revenue"* at **Very-Low certainty** [known: §4 GRADE]. You do not fund and build a self-serve SaaS on a Very-Low-certainty value proposition. You **sell a service, learn what actually works, and productize the repeatable parts once the evidence is yours.**
- Monitoring is commoditized [known: Otterly $29, Rankscale $20, free HubSpot AEO Grader]. A software product would have to compete there or invent a novel wedge; a service sidesteps that entirely.
- You have the two things the evidence says matter most and money can't quickly buy: **distribution** (a livery network) and a **fleet to prove it on** (the missing field experiment).

**The skeptic (product-first / VC-shaped):** "Services don't scale; you're buying yourself a job." **Answer:** at Very-Low evidence certainty, "scale" is premature — the first job is to *manufacture the evidence* that a scalable product could later stand on. Service-first is how you de-risk to the point where product-first is even rational. The dataset you accumulate (which livery pages/reviews/entities moved which engines) is the scalable asset; the service is how you fund and populate it.

**This is wrong if:** you can't convert even a warm livery network into ~5 paying pilots off a real fleet case study — then the *demand*, not just the ROI, is absent, and no shape works.

**Still open — your call:** I've defaulted to **service-first** because the evidence supports it. If you'd rather force the **product-first vertical-SaaS** shape, say so and I'll re-cut Sections A/C/E around it — but the review says that's the weaker evidential bet today.

---

## Section A: Product / Service Architecture

**A1. The offer to sell first: a done-for-you "AI Visibility Sprint" for one livery operator.** A fixed-scope engagement, not a login. You: (1) run a real AI-answer audit (share-of-answer across ChatGPT/Perplexity/Gemini for their key queries); (2) do the proven work — rewrite/generate pages and FAQs with **quotations, statistics, and citations** (the levers with peer-reviewed lift), fix **GBP + reviews + directory/entity consistency** (the off-site signals local AI actually pulls from); (3) re-measure in 30–60 days and hand over a before/after. Software makes delivery cheap; the *deliverable is the outcome*, not the tool.

**A2. Pricing** (`[inferred]`, ranges from `RESEARCH_FINDINGS.md`): Sprint **$500–$1,500 one-time** `[inferred: sits under the $1–3k/mo local-SEO retainer and the $125–1,200/mo GBP-management band you'd displace]`; ongoing **monitoring + monthly optimization $99–$199/mo** `[inferred: above the commodity $29 tool because it bundles done-for-you work + proof, not just a dashboard]`. Note: pure $39 self-serve sits in the **highest-churn ARPU band (5–9%/mo)** [known: ChartMogul/SaaS Capital] — the service tier's higher ARPU is also a *retention* decision, not just a margin one.

**A3. Sequence:** fleet case study (your own) → 3–5 paid pilots in your network → productize the repeatable steps → *then* consider self-serve. Revenue and evidence both come before any SaaS build.

**A4. Build vs. resell vs. don't-build:**
- *Build (cheap, high-value):* content generator upgraded to emit the **proven** techniques (quotes/stats/citations/FAQ-schema), and a thin audit that reports **share-of-answer** on live engines.
- *Resell, don't rebuild:* monitoring — wrap Otterly/Rankscale or a thin Perplexity probe for the proof layer.
- *Don't build yet:* auth, multi-tenant dashboard, billing portal, self-serve UI. Stripe invoice + manual delivery until a queue of paying clients forces automation.

**A5. Engine order:** **Perplexity** first (wired, cheap, cites sources — easiest to measure) → **ChatGPT** (largest assistant audience [known: ~900M WAU]) → **Gemini/Google AI Overviews** last (hardest to measure; and near-me AIO triggers on only ~15% of local-intent queries [known: Whitespark] — don't over-index on it). Optimize per-engine — only ~11% of cited domains overlap across engines [known: Princeton].

*Wrong if: the off-site work (GBP/reviews/directories) turns out to dominate so completely that content generation — your core code asset — is marginal. Mitigate by measuring which lever moved the fleet's numbers.*

## Section B: GEO Technique Strategy — **rewritten to match the evidence**

**B1. What actually works (peer-reviewed).** Per the GEO paper (KDD 2024): **Quotation Addition (~+30–41%), Statistics Addition (~+33%), Cite Sources (~+28%), Fluency (~+15–29%)** on the visibility proxy; **Keyword Stuffing is negative (~−10%)** [known]. But two stages matter and the field conflates them:
- **Selection (get retrieved at all):** driven by topic **relevance** and, for local, **entity presence + reviews + GBP/listings** [known: Wan et al. ACL 2024; local citation studies]. Big-brand bias means small players lose here unless the entity/earned-media work is done.
- **Synthesis (get cited prominently once retrieved):** where the content-craft levers pay off.
A product that only does on-page schema addresses *neither well*.

**B2. Fix the scanner's scoring (it currently measures the wrong things).** Reweight to the evidence:
- ~**60%** content-craft signals: presence/density of **quotations, cited statistics, inline source citations, readability/fluency**.
- ~**30%** selection-gate signals: **query-relevance match, entity/NAP consistency across GBP + directories, review volume/rating**.
- ~**10%** technical schema/markup.
- **Keyword stuffing: penalized, not rewarded** [known: empirically negative].
Headline metric stays **Share-of-Answer** (of the queries that matter, in how many does the business appear, vs. competitors), measured on live engines — the closest honest proxy for the outcome.

**B3. Attribution — say what's true.** ROI is a **black box** [known: §4 measurement]. Do **not** claim GEO caused a booking. Sell **Share-of-Answer delta** (before/after, vs competitors) as the demonstrated outcome, plus AI-referral traffic via UTM'd links as a secondary signal. The honesty is also a moat: the ICML-2026 position paper flags undisclosed-influence risk — being the transparent operator is defensible.

**B4. Content formats, in evidence order:** (1) FAQ/Q&A pages with `FAQPage` schema, stuffed with **real quotes + statistics + citations** (answer-shaped + proven levers); (2) the business/service page; (3) off-site: **review generation, GBP optimization, directory/entity consistency** — because local AI pulls from these, and AI favors earned/third-party media over brand-owned content [known: 2509.08919, preprint]. Page generation is necessary, not sufficient.

*Wrong if: SAGEO Arena's finding generalizes — that these techniques degrade under real retrieval pipelines — in which case the content levers underperform the off-site/entity work and the mix shifts hard toward earned media.*

## Section C: Business Model & Moat

**C1. Customer:** local **ground-transportation/livery operators** (owner-operators, small fleets) — a niche with **no dedicated GEO player** [known: freight-logistics agencies ignore it; "GrowLimo" is a generic agency], reachable at ~$0 CAC through your network. Adjacent local verticals (med-spa, legal — legal has the highest AIO trigger rate [known]) come later.

**C2. Revenue:** service fees now (Sprints), recurring optimization+monitoring later. First **$1k MRR ≈ 6–10 clients at $99–$199/mo** `[inferred]` on top of one-time Sprint cash — a dozens-of-customers target, not thousands.

**C3. Moat — ranked (the review reshuffles this):**
1. **Your proprietary before/after dataset** — because *no independent evidence exists* [known: §3], the first operator with real "we moved this livery business from 1/20 to 9/20 answers" owns the category's only proof. Compounds per client; can't be cloned; is exactly what an acquirer wants.
2. **Distribution / livery network.**
3. **Fleet as living proof + testbed.**
The scanner code is **not** a moat (copyable in a weekend — and it scored the wrong things anyway).

**C4. Distribution:** (1) your network — pitch the fleet case study to 30–50 operators, book pilots; (2) publish the *honest* evidence (your before/after + a plain-English "what the research actually shows about GEO") — in a field full of vendor hype, a calibrated operator voice is differentiated and itself GEO-optimized.

**C5. Exit:** acquisition by an SEO/GEO incumbent (Semrush already bought into Otterly) or a local-marketing platform, valued on the **dataset + vertical playbook**; realistic default is a **profitable niche service** that could be productized. Very-Low ROI certainty argues *against* a moonshot posture — build something real and sellable.

*Wrong if: your livery network is colder than assumed — then CAC isn't ~$0 and C1/C4 weaken.*

## Section D: Risk & Mitigation + Pre-mortem

| Risk | Trigger | Mitigation | Early signal |
|---|---|---|---|
| **Evidence risk (NEW, top)** | GEO's proxy gains don't produce real client outcomes | Prove on your own fleet *before* selling; sell demonstrated Share-of-Answer, not ROI | Fleet before/after shows no lift |
| **Platform** | Google/OpenAI ship free GEO tools | Value is done-for-you + proof, not measurement (already commoditized) | Free tool covers your audit |
| **Algorithm** | Engines shift citation behavior | Monitoring is the hedge you sell; per-engine work | Share-of-Answer swings |
| **Legal/ethical** | Manipulation/disclosure line [known: ICML-26 position paper] | Only truthful content/schema; no fake reviews/cloaking; transparent | Any ask to fabricate |
| **Adoption** | SMBs won't pay | Pre-sell off fleet case study before building | <5/50 pilots convert |
| **Differentiation** | Scanner cloned | Compete on dataset + distribution, not code | Clone appears (expected) |

**Pre-mortem — what kills it in 12 months:** most likely **evidence risk feeding adoption risk** — you sell Sprints, but Share-of-Answer doesn't reliably move for clients (SAGEO's degradation finding was right), churn follows, referrals dry up. **De-risk this week for $0:** run the full optimization on **your own fleet** and measure. If *you* can't move your own numbers with full control and motivation, no client engagement will — and you've learned it before selling anything.

*Wrong if: the killer is actually demand (operators shrug at AI visibility) rather than efficacy — in which case even a working method doesn't sell, and the fallback is Section F4.*

## Section E: Phase 2 Execution (ordered by ROI + evidence-value)

0. **Run the fleet experiment first (highest ROI, $0).** Optimize grandfleets.org fully (content craft + GBP/reviews/directories), baseline and re-measure Share-of-Answer on Perplexity/ChatGPT. *Test: a documented before/after, positive or negative.* This is the go/no-go for everything below.
1. **Un-hardcode the monitor** — `geoproduct/monitor.py`: parameterize location/vertical/competitor terms; strip Atlanta/limo hardcoding. *Test: sensible queries for a non-transport business.*
2. **Share-of-Answer audit command** — new `geoproduct/report.py` + `cli.py`: multi-engine, "you X/N vs competitors." *Test: report shows both hygiene and live citation results.*
3. **Reweight the scorer to the evidence** — `geoproduct/scan.py`: implement B2 weights; detect quotes/stats/citations/fluency; penalize keyword stuffing. *Test: a quote/stat/citation-rich page outscores a keyword-stuffed one.*
4. **Content generator → proven techniques** — `page.py`/`models.py`: `BusinessPage` + `generate_faq_page()` that inject real quotations, statistics, and citations. *Test: output contains cited stats + valid `FAQPage` JSON-LD for a non-transport business.*
5. **Persist runs + diff** — `store.py` (SQLite): the before/after dataset (the moat). *Test: detects Share-of-Answer change between runs.*
6. **Stripe invoice + manual delivery.** No new infra.
7. *(Later)* scheduled monitoring, self-serve — only once pilots create a queue.

## Section F: "What If"

1. **Google ships a free GEO tool** → you're already not selling measurement; double down on done-for-you + proof.
2. **AI stops citing external sources** → GEO shifts to entity/knowledge-graph/directory presence; your off-site work (B4) still applies, the metric changes.
3. **Incumbent (Semrush/HubSpot) enters** → own the livery vertical + dataset they treat as a checkbox; be the acquisition target (Otterly/Semrush precedent).
4. **GEO market never materializes** (efficacy or demand fails) → earliest signal is the fleet experiment or <5/50 pilots; fallback: the assets are a general local-visibility toolkit sold on plain local-SEO value to your own transportation network — a modest, real service.

---

## Required ending

**30/60/90**
- **Day 30 — Evidence, on your own fleet.** Full optimization of grandfleets.org; documented before/after Share-of-Answer on Perplexity + ChatGPT. **Success = a real, honest before/after you can show** (even a null is a finding that saves you months).
- **Day 60 — Demand, from your network.** Pitch that case study to 30–50 operators; **success = 5 paid pilots** (Sprint or pilot fee).
- **Day 90 — Repeatable + recurring.** Ship E1–E5; deliver pilots; convert **≥3 to $99–$199/mo**; dataset has ≥5 before/afters. **Success = first recurring revenue + a 5-client proof dataset.**

**Kill-criteria.** If the **Day-30 fleet experiment shows no Share-of-Answer lift** under your full control → stop; the method doesn't work yet, and selling it would be malpractice. If by **Day-60** fewer than **5/50** warm pitches convert → demand is absent; fall back to F4. If by **Day-90** MRR < ~$200 with churn > adds → the recurring model is dead; keep it one-time-Sprint or shelve.

**The one next action (start tomorrow, $0, highest evidence-value).** Do NOT write code first. Pick 10 real queries your customers would ask an AI ("best black car service to ATL airport," "reliable airport car service in Buckhead," …). Ask them today in ChatGPT and Perplexity; record whether Grand Fleet appears and who does. Then do the proven work on your own site — rewrite the key pages with real quotes, statistics, and citations; tighten your GBP, reviews, and directory listings — and re-ask in 30 days. That before/after is simultaneously your product test, your first sales asset, and the first row of the only dataset in this category that isn't for sale. If it doesn't move, you've saved yourself from building a business on a Very-Low-certainty claim — which is exactly what the evidence says to check first.
