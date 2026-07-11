# Phase 1: GEO Product Strategy — Frontier Reasoning Packet (v2, sharpened)

> **What this is:** A decision brief request, not a research survey. Hand this entire document to a frontier reasoning model (Fable 5, or run it against a frontier model directly). The model does **not** implement anything — it produces one committed strategy that Phase 2 executes from. When the packet is done, hand it back and Phase 2 (TDD execution) begins.

---

## 0. How to answer this prompt (output contract — read first)

You are acting as a founder-level strategist who has to bet their own money on the result. Follow these rules or the packet is worthless:

1. **Decide, don't survey.** Every section ends in ONE recommendation you would stake money on — not a menu of options with "it depends." If you consider alternatives, do it to kill them, not to hedge.
2. **Defend against a named skeptic.** For each major recommendation, name the strongest objection a smart critic would raise and answer it. If you can't answer it, change the recommendation.
3. **Label every claim.** Tag factual claims `[known]` (stated in this doc, or independently verifiable) vs `[inferred]` (your estimate or reasoning). Never present an `[inferred]` number as if it were fact. When you infer a number, show the one-line assumption behind it.
4. **Be numeric.** Prices in dollars. Timelines in days/weeks with dates. Counts as counts. "Affordable," "fast," "significant," "scalable" are banned unless followed by a number.
5. **Reason only from real assets.** Section 1 (Ground Truth) is the honest inventory of what exists. Do **not** build strategy on capabilities we don't have. If a recommendation needs something we don't have, list it as a required build with an effort estimate.
6. **Banned words/moves:** "leverage," "synergy," "robust," "seamless," "revolutionize," "game-changer," and any plan whose first step is "build the full platform." Concrete verbs only.
7. **Falsifier per section.** End each major section with one line: *"This section is wrong if ___"* — the single assumption that, if false, collapses the recommendation.

Your deliverable is a markdown decision brief structured A–F, ending with a pre-mortem, a 30/60/90-day plan, explicit kill-criteria, and **one** next action an executor could start on tomorrow.

---

## 1. Ground Truth: what actually exists (real vs. aspirational)

There is a working codebase at `/Users/impeldown/Projects/geoproduct/` — ~1,150 lines of Python, one commit, 15 passing unit tests. Here is the honest state of each part. **Reason from this, not from marketing descriptions.**

### GEOScanner (`geoproduct/scan.py`) — REAL but shallow
- **What's real:** Takes any `url` + `business_name` (genuinely business-agnostic input). Crawls the page via Crawl4AI's `AsyncWebCrawler`. Returns a 0–100 "AI visibility score" across 6 factors + text recommendations. 8 tests pass. Live-ran on grandfleets.org → 20/100.
- **What's aspirational / limited:**
  - The score is computed by **regex/substring matching on raw HTML** — e.g. "has schema" = the string `ld+json` or `schema.org` appears; "citation signal" = business name inside an `<h1>–<h3>`. **It never queries an AI engine.** So the "AI visibility score" measures HTML hygiene, not whether the business actually appears in AI answers. Two businesses with identical scores can have opposite real-world AI visibility.
  - The adaptive multi-page crawl runs in a `try/except: pass`, and **its content is never fed into the score** (only the single homepage's HTML/markdown is scored). `confidence` is hardcoded to `0.5`; `crawled_urls` is always just `[url]`.
  - **Net:** it's a fast, free, generic *site-hygiene* checker. It is not (yet) an AI-visibility measurement.

### PageGenerator (`geoproduct/page.py`) — TRANSPORTATION-ONLY
- The only public method is `generate_driver_page(DriverPage)`. Every path is hard-wired to chauffeur/Atlanta: `city="Atlanta"`, `state="GA"`, lat/lon `33.749/-84.388`, `vehicle_type="Black SUV"`, Hartsfield-Jackson ATL, Buckhead/Midtown/Downtown, "independent chauffeur," canonical `grandfleets.com`.
- **There is no generic-business page generator.** Any claim that this was "generalized to any business type" is false as of this codebase. Making it business-agnostic is a *build task*, not an existing capability.
- **What's real:** it does emit clean Schema.org `LocalBusiness` JSON-LD + semantic HTML5 + Review schema. The *technique* is sound; only the *inputs* are hardcoded.

### AnswerMonitor (`geoproduct/monitor.py`) — TRANSPORTATION-ONLY, one engine
- Queries **Perplexity only**. Without a `PERPLEXITY_API_KEY` it returns a no-op "not checked" result (degrades to nothing, not to a fallback).
- Hard-wired to Atlanta transportation: injects *"Focus on businesses in Atlanta, Georgia"* into every query; competitor-extraction regex is literally `Limo|Transport|Car Service|Chauffeur|Shuttle|Cab|Taxi`; `monitor_drivers` only builds chauffeur queries. Competitor extraction is a crude capitalized-phrase regex (will surface false positives).
- **What's real:** the Perplexity round-trip + "does the name appear + who else appears" logic works. Generalizing queries and adding engines are build tasks.

### Infrastructure — NONE yet
No auth, no database, no persistence beyond terminal output / saved HTML files, no web UI, no scheduler (the monitor is "cron-friendly" but nothing schedules it), no multi-tenancy, no billing, no API surface beyond the CLI.

### The "IP" claims — unverified in this repo
The adaptive-crawler formal-verification / academic-paper / "PR #2070" / "8 merged fixes" claims refer to a **separate** fork/repo. None of it is present or wired into this product, and the adaptive crawler here does not affect any user-visible output. Treat it as a *potential* asset to be validated, not a shipped differentiator.

**Summary of the real starting asset:** a free, generic-input **site-hygiene scanner** + a working but **transportation-specific** page generator and Perplexity monitor. That is the foundation. Everything else is a build.

---

## 2. The Central Decision (resolve this FIRST — it reframes everything after it)

Three facts are in tension and you must reconcile them before answering A–F:

- **The thesis** wants a **business-agnostic / horizontal** product ("every business will need this").
- **The code** is, in practice, a **transportation/local-services vertical** tool (2 of 3 modules are Atlanta-limo-specific; only the scanner is generic).
- **The market analysis** (Section 3) lists **"no vertical-specific GEO tool"** as an open gap (opportunity #6) — i.e. the whitespace is vertical, and every named competitor is horizontal/enterprise.

**Decide:** vertical-first or horizontal-first as the day-1 wedge?
- Pick one. Defend it against the opposite case. State the 2–3 conditions under which you'd be wrong.
- "Business-agnostic" is allowed as an *endgame*, but it cannot be a free day-1 assumption — if you choose horizontal-first, you must budget the rewrite of the page generator and monitor and justify the slower path to first revenue.
- If vertical-first: name the *specific* vertical (transportation? all local services? something narrower?) and say why that one, given the code we already have.

*This section is wrong if ___.*

---

## 3. Market context (recon data — treat competitor internals as `[inferred]` unless you can verify)

**The field.** "GEO" (Generative Engine Optimization) is an established term with a Wikipedia page; AEO/LLMO/AIO/AI-SEO are used interchangeably. The field is ~18–24 months old. Google published GEO guidance in 2026 essentially framing it as "still SEO." OpenAI and Google began monetizing AI search results (early 2026). No academic consensus (OpenAlex returns zero papers for the exact term).

**Named competitors** (focus/scale as publicly positioned — you do **not** have their pricing; flag any pricing you cite as `[inferred]`):

| Competitor | Founded | Positioning | Scale |
|---|---|---|---|
| Otterly.ai | 2024 (Austria) | GEO monitoring / LLM visibility tracking | Semrush partnership (Jan 2025) |
| Writesonic | ~2020 | AI-visibility + GEO platform | Enterprise / agencies / D2C |
| Conductor | 2006 | Enterprise SEO/GEO | Large enterprise |
| Similarweb | ~2013 | Web analytics + GEO tools | Public (NYSE) |
| Muck Rack | 2009 | PR platform + GEO | PR/comms vertical |
| Sitecore | ~2001 | Enterprise CMS + AI | Enterprise |

**Claimed gaps (validate, don't assume):** no SMB-focused GEO tool; no self-serve paste-a-URL scanner; no open-source GEO tool; no GEO landing-page generator; no affordable monitoring; no vertical-specific GEO; no GEO marketplace. Where a "gap" is actually served by an existing product you know of, say so — a false gap is a trap.

**Technical signals that plausibly drive AI citation** (starting hypotheses, not settled fact): Schema.org JSON-LD; authority pages (about/contact/privacy); business name in headings + structured data; content freshness; natural semantic relevance (not stuffing); crawlable internal linking (`<a href>`, not JS nav); canonical + meta; third-party citations (Wikipedia/news/directories); clear heading hierarchy. **Which of these actually move AI citations, and by how much, is unknown — see Section B.**

---

## Section A: Product Architecture Strategy

Given the real assets in Section 1 and your Section 2 decision:
1. **The one product to ship first.** Which single module (or thin combination) is the wedge, and what is the smallest version that a stranger would pay for or hand over their email for? Name what you'd cut.
2. **Pricing & packaging.** Exact tiers and dollar amounts. If there's a free tier, state precisely what it gives away and what it withholds to drive upgrade. Price relative to competitors — flag competitor prices as `[inferred]`.
3. **Launch sequence.** The specific order (e.g. free scanner as lead-gen → generated pages as paid upsell → monitoring as recurring). Justify the order by *what produces revenue or list-growth fastest*, not by what's technically neat.
4. **Required builds.** Given "no infra exists," list the minimum to charge a customer: auth, payment, persistence, dashboard, hosting for generated pages, scheduler. Estimate each in coding-sessions. Ruthlessly separate "needed for first dollar" from "needed later."
5. **AI-engine coverage order.** Which engines to monitor first (Perplexity is already wired; Google AI Overviews, ChatGPT, Bing Copilot are not) and why that order — cost, API availability, and where our target customers' buyers actually search.

*This section is wrong if ___.*

## Section B: GEO Technique Strategy

1. **What actually makes a business citable in AI answers** — go past "add schema." What do these models attend to when they choose a source? Distinguish techniques we can *verify* move the needle from folklore.
2. **Fix the scanner's core weakness.** Today the score is HTML-pattern matching with no AI signal. Design the v1 scoring model: which factors, what weights, and *how to fold in real citation data* (from the monitor) so the score predicts actual AI visibility rather than HTML hygiene. Be concrete about the feedback loop.
3. **The attribution problem.** You can't prove an AI citation caused a sale. Name the proxy metrics that close the gap enough to justify a subscription (e.g. citation-rate delta, share-of-answer vs competitors, referral traffic from AI engines). Which one becomes the product's headline number?
4. **Content generation strategy.** Beyond one landing page: FAQ pages, structured Q&A, data feeds, review schema? What content *format* gets cited most, and which of these is worth building given the page generator we already have?

*This section is wrong if ___.*

## Section C: Business Model & Market Strategy

1. **Primary customer** — one buyer, defended. SMB owner, agency, enterprise, or a single vertical? Tie the choice to who feels the pain *and can be reached cheaply* by a solo/small team.
2. **Revenue model** — subscription / per-scan / marketplace / freemium-with-paid-monitoring. Pick the primary line and say what the first $1k MRR concretely looks like (how many customers × what price).
3. **Moat** — what compounds and resists copying? The scanner can be cloned in a weekend (say so). What can't be? (data from monitoring over time? a vertical's trust/network? the adaptive-crawler IP *if* validated? open-source distribution?) Rank by durability.
4. **Distribution** — the top 2 channels a small team can actually run, with the first concrete campaign for each. "SEO/content" only counts if you specify the first 5 assets.
5. **Exit** — acquisition (name likely acquirers and why), standalone, or lifestyle. Let this inform how much moat vs. speed to prioritize.

*This section is wrong if ___.*

## Section D: Risk & Mitigation (pre-mortem)

For each risk: state the trigger, the impact, the mitigation, and the *early-warning signal* you'd watch.
1. **Platform risk** — Google/OpenAI ship a free GEO tool.
2. **Algorithm risk** — engines silently change citation behavior.
3. **Legal/ethical risk** — where is the line between optimization and manipulation? What do we refuse to build?
4. **Adoption risk** — SMBs barely pay for SEO; why would they pay for GEO?
5. **Differentiation risk** — the scanner is copyable in a weekend; what's the answer?

Then write the **pre-mortem**: *"It's 12 months from now and this failed. What killed it?"* — the single most likely cause, and what we'd do today to de-risk it.

*This section is wrong if ___.*

## Section E: Phase 2 Execution Plan

A concrete, ordered task list. Each task:
- Bite-sized (one coding session).
- Exact file paths from the real codebase (`geoproduct/scan.py`, `page.py`, `monitor.py`, `cli.py`, `models.py`) — and name new files where needed.
- Ordered by ROI: what ships revenue or list-growth fastest goes first.
- Testable: name the test that proves it works.

Front-load the tasks that turn the real assets into something chargeable. Flag any task that depends on an unbuilt capability from Section A.4.

## Section F: "What If" Scenarios

Short, decisive answers (pivot target named, not "we'd reassess"):
1. Google ships a free GEO tool tomorrow → pivot to what?
2. AI engines stop citing external sources entirely → what remains of the business?
3. A well-funded incumbent (Semrush/Ahrefs/HubSpot) enters GEO → how do we survive or get bought?
4. The GEO market never materializes → what's the earliest signal, and what's the fallback use of these assets?

---

## Constraints (hard)

- **Zero-cost preference.** Free tiers, open-source, self-hosted first. No service requiring a credit card before revenue.
- **Leverage the real assets** in Section 1 — build on the scanner/page/monitor; don't propose a from-scratch rewrite unless you justify it against speed-to-revenue.
- **Business-agnostic is an endgame, not a day-1 given** — see Section 2.
- **Speed to revenue dominates.** The first dollar matters more than the perfect architecture.

## Required ending

Close with:
1. **A 30/60/90-day plan** — three milestones, each with a measurable success criterion.
2. **Kill-criteria** — the specific result by which date that means "stop, this isn't working."
3. **The one next action** — a single paragraph an executor could read and start building from tomorrow morning.
