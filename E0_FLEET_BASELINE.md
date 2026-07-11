# E0 — Fleet Experiment Baseline

> Created: 2026-07-11 | Operator: Doffy | Fleet: Grand Fleet Logistics (grandfleets.org)
> **Status: BASELINE RECORDED — awaiting operator manual ChatGPT/Perplexity queries**

## Phase A: Baseline Measurement (today)

### Site scan (automated — live Crawl4AI run on grandfleets.org)

| Metric | Value |
|---|---|
| Scanner Score | **30/100** |
| Schema.org | ✗ None |
| Authority Pages (/about, /contact, /privacy) | ✗ None detected |
| Citation Signals (business name in H1-H3 + schema) | ✗ None |
| Content Freshness | ~365 days (no current-year dates) |
| Internal Links | 0 (SPA — JS-rendered, no `<a href>` crawlable links) |
| Pages Crawled | 1 (adaptive crawl found no additional links) |
| Title | "Grand Fleet Logistics — Dispatch" |
| H1 | "GRAND FLEET LOGISTICS" |
| Content | Dispatch dashboard (demand zones, events, fleet ops) — NOT a marketing/business site |

### 10 Real Customer Queries (for manual ChatGPT + Perplexity check)

**Instructions for operator:** Ask each query in ChatGPT and Perplexity. Record whether Grand Fleet / Grand Fleet Logistics appears, and who DOES appear. Fresh sessions recommended.

| # | Query | ChatGPT (appears? competitors?) | Perplexity (appears? competitors?) |
|---|---|---|---|
| 1 | best black car service to ATL airport | _pending manual_ | _pending manual_ |
| 2 | reliable airport car service in Buckhead Atlanta | _pending_ | _pending_ |
| 3 | luxury car service Atlanta for business travel | _pending_ | _pending_ |
| 4 | best chauffeur service Atlanta GA | _pending_ | _pending_ |
| 5 | Atlanta airport limo service | _pending_ | _pending_ |
| 6 | executive car service Atlanta GA | _pending_ | _pending_ |
| 7 | 24 hour car service Atlanta | _pending_ | _pending_ |
| 8 | private car service Midtown Atlanta | _pending_ | _pending_ |
| 9 | corporate transportation Atlanta | _pending_ | _pending_ |
| 10 | best limo service to Hartsfield-Jackson | _pending_ | _pending_ |

**Share-of-Answer (baseline):** _pending — fill after manual queries_
- Appears in: _/10 ChatGPT · _/10 Perplexity
- Competitors cited: _TBD_

---

### Open Answer-Engine (proxy) baseline — automated run, 2026-07-11

> **Method:** open web search (ddgs) → local-LLM synthesis, via `run_e0_baseline.py` + `geoproduct/answer_engine.py`. **This is a PROXY** — a self-hosted open answer engine, NOT the real ChatGPT / Perplexity. Directional internal signal only.
> **Config:** model = `qwythos-9b-...-uncensored-heretic` (9B — the 35B/26B wouldn't fit in available RAM); snippets-only (Crawl4AI enrichment held back due to memory pressure). Re-run richer with the 35B + crawler (`python run_e0_baseline.py`) after freeing RAM.

**Share-of-Answer (proxy): 0 / 10.** Grand Fleet Logistics appears in **none** of the 10 queries; every query surfaces competitors instead — consistent with the 30/100 site scan (React SPA, no citable content).

| # | Query | Grand Fleet? | Competitors surfaced (proxy) |
|---|---|---|---|
| 1 | best black car service to ATL airport | ✗ absent | AtlantaBlackCarLimo, Elite Black Car Services, Mears |
| 2 | reliable airport car service in Buckhead Atlanta | ✗ | Cowry Limousines, EarthTran |
| 3 | luxury car service Atlanta for business travel | ✗ | PIER Atlanta, Grand Limousine, Around Atlanta Limousines |
| 4 | best chauffeur service Atlanta GA | ✗ | Chauffeurs Lane, United Global Limo |
| 5 | Atlanta airport limo service | ✗ | Atlanta Limousine Service, Top Hat Limousine, SUV On Demand |
| 6 | executive car service Atlanta GA | ✗ | Execucar, ECS Transportation Group, Carey, Atlantic Limo |
| 7 | 24 hour car service Atlanta | ✗ | SDC Executive Transportation, Atlanta Car Service, Cowry |
| 8 | private car service Midtown Atlanta | ✗ | Detailed Drivers, Around Atlanta Limousine |
| 9 | corporate transportation Atlanta | ✗ | Atlantic Limousine & Transportation, Ambassador Global Chauffeur |
| 10 | best limo service to Hartsfield-Jackson | ✗ | United Global Limo, EarthTran, Premier Private Rides, Limo Services Atlanta |

**Most AI-visible competitors to displace** (appear in ≥2 queries): **United Global Limo, EarthTran, Cowry, Around Atlanta Limousine.**

**Read:** baseline proxy Share-of-Answer = **0/10**. After Phase B (add /about, /services, /faq with quotations + statistics + citations, and fix GBP / reviews / directory consistency), re-run this exact script — any move above 0/10 is the first efficacy signal. Then confirm against the *real* engines (manual table above, or Perplexity API).

---

### Positive-control test — Blacklane (does the tool detect a *visible* company?)

Ran the same 10 queries with `--target "Blacklane"`. **Blacklane: 0/10** — a global luxury-chauffeur brand is invisible on hyperlocal Atlanta queries. But the run's leaderboard shows real companies at **2/10**, and the same names recur across independent runs — so the tool detects genuine visibility, and **Grand Fleet's 0/10 is real, not an artifact.**

**Leaderboard (single run; ≥2/10 are cross-run-consistent, 1/10 is noise):**

| Appears | Company |
|---|---|
| 2/10 | EarthTran Global Limousine · Chauffeurs Lane · Atlanta Elite Limo · Action Limousine · SUV on Demand |
| 1/10 | ~20 others (verify before trusting — some are name fragments) |

**Displacement targets (consistent across runs):** EarthTran Global Limousine (leader), Chauffeurs Lane, Around Atlanta Limousine, United Global.

**Strategic read:** local specificity beats brand size — even Blacklane can't win "Atlanta" queries without local entity/review/directory signals. You don't need to out-brand the giants; win *local*. Confirms the strategy's GBP + reviews + directories emphasis.

---

### 3-run averaged baseline (stabilized, 2026-07-11)

Ran the 10 queries ×3 (`--repeat 3` = 30 answers) to cut single-run noise. **The averaging changed the ranking** — single runs overstated EarthTran.

**Grand Fleet Logistics: 0.0 / 10** — absent in 0/3 runs on every query. A solid, repeatable **zero**.

**De-noised leaderboard** (avg appearances per 10 queries):

| Avg /10 | Company |
|---|---|
| ~2.7 | **Chauffeurs Lane** |
| ~2.7 | **United Global** (combining its two name variants: "…Airport Transportation & Chauffeur Services" + "…Limo") |
| ~1.3 | 5 Star Rides · Mears |
| ~1.0 | Action Limousine · Cowry Limousines · Ascend Executive · Brown Luxury · Premier Luxury · Elite Limo · Grand Limousine · Cooper Global |
| ~0.7 | EarthTran Global Limousine · Elite Black Car Services · SUV On Demand · … |

**Refined displacement targets:** **Chauffeurs Lane** and **United Global** are the genuine leaders (EarthTran, strong in single runs, settled mid-pack — the averaging worked).

**Data-quality note:** the proxy fragments/duplicates names ("United Global…" split across 2 variants) and occasionally emits junk ("24 Hour Towing Services", generic slugs). Trust the top cluster; entity-normalize before acting on the long tail. Confirm against the real engines with the ChatGPT/Perplexity prompt.

---

### Real-engine check (ChatGPT with search, with citations) — operator-run, 2026-07-11

Same 10 queries on **ChatGPT (web search on)**, which returned source citations. **This is the trustworthy measurement; the local proxy above is a rough free signal.**

**Grand Fleet Logistics: 0/10 — confirmed on the real engine.** The proxy wasn't lying — you're genuinely invisible.

**Real leaderboard (who actually wins Atlanta AI answers):**

| Real /10 | Company |
|---|---|
| 9/10 | **Cooper Global Chauffeured Transportation** |
| 8/10 | **EarthTran Global Limousine · Chauffeurs Lane · White Glove Transportation Services** |
| 5/10 | Carey Atlanta · Greene Worldwide · LAAC Car Service · Action Worldwide · Atlantic Limousine |
| 2/10 | Around Atlanta Limousines |

**Proxy vs. real — how good was the free local tool?**
- ✅ Got the call that matters right: Grand Fleet = 0, Chauffeurs Lane = top.
- ❌ Overstated **United Global** (proxy ~2.7 → real **0/10** — a 9B artifact).
- ❌ Understated **EarthTran** (proxy 0.7 → real 8/10) and **missed Cooper Global / White Glove** (real top-4).
- **Verdict:** the proxy is a directionally-useful $0 signal but unreliable on specifics. Use the **real engine** for targets; use the proxy for cheap repeated deltas.

**The mechanism (from the citations) — this is the GEO playbook to copy:** winners are cited via their **own optimized sites** (earthtranlimo.com, chauffeurslane.com, cooperglobal.com, greeneworldwidetransportation.com, wgtservices.com — several tagged `utm_source=chatgpt.com`), **review platforms** (BBB, Birdeye), and **Reddit** (r/Atlanta rec threads). Optimized own-site + review presence + community mentions.

**True displacement targets:** Cooper Global (9), EarthTran (8), Chauffeurs Lane (8), White Glove (8).

---

## Phase B: Optimization (to be done Jan 11–Jul 11 window)

What the evidence says to do (from Pillar 2 / Section B of strategy packet):

### On-site (content craft — the 60%)
1. Add `/about` page with real company history, fleet size, service area, real customer quotes
2. Add `/services` page listing each service with **cited statistics** (e.g., "ATL processes 275K passengers/day") and real testimonials
3. Add FAQ page with `FAQPage` schema — answer questions like "How much is a black car from Buckhead to ATL?", "Do you offer hourly service?", "What vehicles are available?"
4. Ensure Grand Fleet Logistics appears in H1/H2 on every content page
5. Add `LocalBusiness` or `Organization` JSON-LD schema to all pages
6. Add current-year dates in content footers

### Off-site (entity/review/directory — the 30%)
7. Google Business Profile audit: verify NAP consistency, add services, respond to reviews
8. Directory consistency: Yelp, TripAdvisor, industry directories (Limo Anywhere, Ground Transport associations)
9. Review generation campaign (ethical: ask real customers, no incentives)

### Schema hygiene (the 10%)
10. Add `Organization` or `LocalBusiness` JSON-LD with full NAP + geo

---

## Phase C: Re-measure (target: ~Aug 10, 2026)

Re-run scanner + re-ask the 10 queries on ChatGPT + Perplexity. Record delta.

## Go/No-Go Criteria (from strategy)
- **GO:** measurable Share-of-Answer lift (even 0/10 → 2/10 is a signal)
- **NO-GO:** zero lift → stop, the method doesn't work yet
- **KILL:** if with full control and motivation, you can't move your own numbers → no client engagement will

---

## Blockers & Notes
- **Web tools not configured** — no Firecrawl API key. Web search and extraction are unavailable. Manual ChatGPT/Perplexity queries required.
- **No Perplexity API key** — the `monitor` command in the CLI can't run automated Perplexity checks.
- **grandfleets.org is a React SPA** — the dispatch dashboard has no crawlable internal links. Content pages would need to be separate routes or a different subdomain/path that render server-side HTML (or are pre-rendered).
