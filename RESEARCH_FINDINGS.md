# GEO Strategy — Empirical Research Findings (2026-07-11)

Primary-source evidence gathered to ground the strategy. Confidence tags: H(igh)/M(ed)/L(ow). Numbers that vary between sources are shown as ranges with the discrepancy noted.

## 1. What techniques empirically move AI visibility (the GEO paper)

**Source:** Aggarwal, Murahari, Rajpurohit, Kalyan, Narasimhan, Deshpande — "GEO: Generative Engine Optimization," **KDD 2024**, arXiv **2311.09735**. Peer-reviewed (ACM SIGKDD). [H]

- **GEO-BENCH:** 10,000 queries, 9 datasets, 25 domains (8K train / 1K val / 1K test). [H]
- **Two metrics:** Position-Adjusted Word Count (citation word-count × positional decay) and Subjective Impression (LLM-judged relevance/influence/uniqueness). [H]
- **Headline:** GEO methods boost visibility **up to ~40%**. [H]
- **Method ranking (relative lift; exact % varies by metric/source — ordering is the robust signal):** [H for ordering, M for exact %]
  - **Quotation Addition** — top performer (~22–41%)
  - **Statistics Addition** — ~33% (PAWC); +~37% on Subjective Impression
  - **Cite Sources** — ~28%
  - **Fluency Optimization** — ~28%
  - **Technical Terms** — ~18%; **Easy-to-Understand** ~13%; **Authoritative** ~12%
  - **Unique Words** — minimal
  - **Keyword Stuffing** — **NEGATIVE (~ −8% to −10%)** — classic SEO does NOT transfer [H]
- **Underdog effect:** lower-ranked sources gain most — up to **+115% for a rank-5 source** vs **−30% for rank-1**. GEO disproportionately helps currently-invisible small players. [H]
- **Generalization:** top methods re-validated on **Perplexity.ai with 200 real queries**; held up. [H]
- **Domain-specific:** efficacy varies by domain → the paper explicitly calls for **domain-specific optimization**. [H] — direct academic support for a vertical approach.

**Implication:** the winning levers are **content-level** (quotes, statistics, citations, fluent authoritative writing), NOT technical schema/keyword hygiene. Keyword density — which our current scanner scores — is empirically worthless-to-negative. Value lives in *generating optimized content*, not *scoring HTML*.

## 2. Market & adoption (the opportunity is real and urgent)

- **45% of consumers used AI (ChatGPT/Gemini/Perplexity) to find local businesses in the past year, up from 6% a year prior** — BrightLocal 2026 Local Consumer Review Survey. [H] Explosive adoption.
- **Only ~1.2% of local businesses get recommended by AI** — SearchAtlas / industry press (2026). The other ~98.8% are invisible. [M — single-study stat] Huge gap; matches the paper's "underdogs gain most."
- **Overlap between Google top-10 organic and AI citations has fallen below ~20%** — 2026 studies. [M] Classic SEO ranking ≠ AI citation; GEO is a genuinely different game.
- **Only ~11% of cited domains are shared across ChatGPT, Gemini, and Perplexity** — Princeton research. [M] Each engine weights different signals → per-engine optimization + multi-engine monitoring have real value.
- **"Near me" AI answers pull from Google Business Profiles, websites, industry directories, and reviews** — 2026 local studies. [M] Done-for-you must cover **off-site** (GBP, directories, reviews), not just generate a page.
- **Vertical trigger rates vary widely:** >75% of **legal** queries trigger AI Overviews (highest professional-services vertical). [M] Some verticals are far more AI-answered than others — pick high-trigger verticals.
- Cited primary studies to mine further: SearchAtlas 104,855-citation study, SOCi 2026 Local Visibility Index, Yext AI Citation Study, Princeton GEO research, BrightLocal 2026.

## 3. Competitive landscape & pricing (VERIFIED 2026) — the gaps are mostly CLOSED

| Tool | Entry price | Notes | Positioning |
|---|---|---|---|
| Rankscale.ai | **$20/mo** | cheapest paid | SMB self-serve |
| Otterly.ai | **$29/mo** (Lite) | 15 prompts, 4 engines, 1,000 URL audits; $189/$489 higher | SMB→mid |
| Prompt Monitor | $29/mo | brand mentions | SMB |
| Ayzeo | **$39/mo** | explicitly SMB-focused | SMB |
| Frase | ~$39/mo (annual) | ties citation tracking to content workflow | SMB |
| Peec AI | $95/$245/$495 | prompt+model based | agency/mid |
| Profound | $99 (ChatGPT only) / $399 multi-engine / $2–5k ent | multi-engine gated high | mid→enterprise |
| SE Ranking | ~$103/mo | SEO + AI monitoring | mid |
| Evertune, Writesonic, Similarweb, Conductor | mid→enterprise | | enterprise |
| **Free scanners** | $0 | HubSpot **AEO Grader**, "Am I Visible on AI," **LLMrefs**, GEO Scout, SUSO checker | lead-gen |

**Verdict on the original prompt's "gaps":**
- "No SMB-priced self-serve GEO tool" → **CLOSED** (Rankscale $20, Otterly $29, Ayzeo $39). [H]
- "No free GEO scanner" → **CLOSED** (HubSpot AEO Grader + several free tools). [H]
- "No self-serve paste-a-URL scanner" → **CLOSED**. [H]
- "No vertical-specific / local GEO" → **PARTIALLY OPEN**. Done-for-you local exists (**Cheers**: manages site+reviews+listings+schema+content). Freight/logistics GEO agencies exist (First Page Sage, Genevate, Focus Digital, Driven Metrics, Virayo, Elevation). **BUT no dedicated ground-transportation/limo/livery GEO player found.** [M]
- "No GEO landing-page generator / done-for-you execution" → **EMERGING but thin** — most tools only *measure*; few *generate/fix*. [M]

**Bottom line:** the **measurement/monitoring layer is commoditized** ($20–39, some free, incl. HubSpot). A solo, late (mid-2026) horizontal scanner-SaaS is a red ocean. The still-open ground is **done-for-you execution in a distributable vertical**, and the founder's **livery vertical specifically has no dedicated GEO player.**

## 4. Competitor model signals
- **GrowLimo** (growlimo.com) — general marketing agency (Albuquerque), NOT limo-specific despite the name. Uses "free 30-min strategy session + custom audit" → done-for-you. Confirms the audit-to-service funnel works. [H]
- **Cheers** — done-for-you AI-visibility platform (website, reviews, listings, structured data, local content). The closest model to a defensible local play. [M]
- Transportation GEO agencies target **freight/logistics**, not ground transport. [H]
