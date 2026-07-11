# Systematic Literature Review — Does GEO Work?

*Conducted with the `systematic-lit-review` protocol (senior-research-librarian mode). Full Review tier. Search date: 2026-07-11.*

**Scope (PICO-ish).** For businesses, especially local/SMB [Population], do GEO/AEO content and technical optimizations [Intervention] — vs. unoptimized or classic-SEO content [Comparison] — increase (a) citation/visibility in AI answer engines and (b) downstream traffic/revenue [Outcomes], over 2023–2026 [Timeframe]? **In scope:** peer-reviewed CS/IR venues and named industry studies on AI-answer citation and its business impact. **Out of scope:** general SEO efficacy, paid-AI-placement, prompt-injection attack literature (noted only where it bears on GEO-as-manipulation).

**Mode.** No systematic review of GEO exists in PROSPERO, Cochrane, or Epistemonikos (searched; the only Epistemonikos hit was an unrelated health-economics review). Therefore this is a **build** (evidence-map) review, not an audit of a prior one.

**One-line answer up front:** the *narrow* claim — "adding quotes/statistics/citations to already-relevant content raises its prominence in AI answers on proxy metrics" — is **moderately supported by one good peer-reviewed experiment**. The *load-bearing business claim* — "GEO reliably drives AI citations on live engines and produces measurable revenue for local SMBs" — is **Low-to-Very-Low certainty and rests almost entirely on studies produced by companies that sell GEO tools.**

---

## 1. Empirical & Raw Datasets

**GEO-BENCH** — Hugging Face `GEO-Optim/geo-bench`; code at github.com/GEO-optim/GEO. **N = 10,000 queries** (8K train / 1K val / 1K test) drawn from **9 sources**: MS MARCO, ORCAS-I, Natural Questions (real Bing/Google user queries), AllSouls, LIMA, Davinci-Debate, ELI5, Perplexity.ai Discover, and GPT-4-generated queries; tagged across ~25 domains. **Access: open.** The single most important artifact — every academic GEO result traces to it. Caveat: queries are predominantly *informational*; transactional/local "near me" intent is under-represented, so the benchmark is indirect evidence for the local-business question.

**ConflictingQA** (Wan et al., 2024) — controversial queries paired with real-world conflicting evidence, built to test what evidence LLMs find convincing. **Access: open** (with the ACL paper). Primary data behind the strongest retrieval-stage counter-finding (§5).

**E-GEO testbed** (preprint, Nov 2025) — **>7,000 realistic multi-sentence consumer product queries** paired with product listings; the first e-commerce GEO benchmark. **Access: open** (arXiv 2511.20867). Extends GEO-BENCH toward commercial queries.

**Proprietary vendor "datasets" — named but NOT independently accessible (access: restricted/commercial):** Profound (~4B+ citations), Ahrefs Brand Radar (76.7M AI Overviews), SOCi Local Visibility Index (350K locations / 2,751 brands), Yext (6.8M citations), Uberall (restaurant-visibility sample). These generate most cited "AI-search statistics," but the raw data cannot be inspected, re-analyzed, or replicated by a third party — a §4 transparency problem, not a usable dataset.

*Datasets suffice for the academic question; there is **no open dataset linking AI citations to business revenue** — the commercial-outcome question has no primary data underneath it.*

---

## 2. Peer-Reviewed Academic Literature

Led by the top of the hierarchy. Note: this is a computational-experiment field — the relevant "tier" analog is *controlled experiment on a proxy outcome*, not clinical RCT.

**① Aggarwal, Murahari, Rajpurohit, Kalyan, Narasimhan, Deshpande — "GEO: Generative Engine Optimization."** KDD 2024 (ACM SIGKDD), DOI 10.1145/3637528.3671900; arXiv 2311.09735. **Peer-reviewed — the anchor.** Controlled experiment over GEO-BENCH testing 9 content methods. **Primary effect sizes (Position-Adjusted Word Count, relative lift):** Quotation Addition ~top (~+30–41%), Statistics Addition ~+33%, Cite Sources ~+28%, Fluency ~+15–29%, Technical Terms ~+18%, Easy-to-Understand ~+13%, Authoritative ~+12–19%, Unique Words ~+6%, **Keyword Stuffing ≈ −8 to −10% (negative).** Headline: "up to ~40%." **Democratization finding:** a rank-5 source gained ~**+115%**, rank-1 **−30%**. **External validation:** top methods re-tested on **Perplexity.ai, 200 real queries** — held up. Magnitude interpretation: these are large *relative* gains on a *proxy* metric (words attributable to a source, position-weighted), not clicks, citations-on-a-live-engine-at-scale, or revenue.

**② Liu, Zhang, Liang — "Evaluating Verifiability in Generative Search Engines."** Findings of EMNLP 2023; arXiv 2304.09848. **Peer-reviewed.** Across Bing Chat, NeevaAI, Perplexity, YouChat: **citation recall 51.5%, precision 74.5%** — barely half of generated statements are fully supported by their citations. Bears directly on §5: the channel GEO optimizes ("being cited") is itself only ~half-reliable.

**③ Wan, Wallace, Klein — "What Evidence Do Language Models Find Convincing?"** ACL 2024 (Long); arXiv 2402.11782. **Peer-reviewed.** Using ConflictingQA: **LLMs overwhelmingly weight topic/semantic relevance when selecting evidence and largely ignore the human-authority signals** (scientific citations, references, neutral tone) that several GEO methods add. The key nuance: GEO's "Authoritative"/"Cite Sources" gains likely operate at *answer-synthesis*, not at *source-selection*.

**④ "Search Engines in the AI Era: The False Promise of Factual and Verifiable Source-Cited Responses in LLM-based Search."** ACM FAccT 2025; DOI 10.1145/3715275.3732089. **Peer-reviewed venue** (specific numbers = Medium confidence from secondary read): citations are highly concentrated, and a large share of answers rely on parametric memory with no/weak external citation.

**⑤ Position paper — "Generative Engine Optimization Creates Underexamined Risks…"** ICML 2026 **Position Track (peer-reviewed)**; arXiv 2606.12439. Not an effect-size study but a methodological critique: identifies **concentration risk**, **undisclosed commercial influence** in AI answers, and an **academic-industry blind spot** (offline eval ≠ deployed performance). An independent, non-vendor source corroborating §4's bias findings.

**Preprints (NOT peer-reviewed — flagged) building on ①:** "GEO: How to Dominate AI Search" (2509.08919, empirical — **overwhelming AI bias toward earned/third-party media over brand-owned content**; "big-brand bias"); "SAGEO Arena" (2602.12187 — realistic-setting critique, §3/§5); E-GEO (2511.20867); AgenticGEO (2603.20213); IF-GEO (2601.13938); "Diagnosing & Repairing Citation Failures in GEO" (2603.09296); "GEO16 citation-behavior" (2509.10762); "What Generative Search Engines Like" (2510.11438). The field has ~a dozen 2025–26 preprints; **almost none peer-reviewed yet.**

---

## 3. Replication & Open Science Verification

- **Reproducibility (in principle): strong for the anchor.** GEO-BENCH + code are openly released (HF + GitHub) — better open-science hygiene than most of CS. No pre-registration, but that is not the norm for CS experiments; not counted against it.
- **Internal external-validity check:** the authors' own 200-query Perplexity test is a *within-paper* replication on one live engine — encouraging but single-engine and small.
- **Independent replication of the headline effect on live engines: essentially absent.** Many groups *use* GEO-BENCH to build new methods (E-GEO, IF-GEO, AgenticGEO), but that is extension, not replication of the ~40% claim under independent conditions.
- **The one realistic-conditions test points the other way.** **SAGEO Arena** (preprint) evaluates GEO end-to-end (with retrieval + reranking + schema, which the original abstracts away) and reports prior techniques "remain largely impractical under realistic conditions and often **degrade** performance in retrieval and reranking." This is the closest thing to a replication attempt in a deployment-like setting, and it is a **partial failure** — a critical signal that the proxy-metric gains may not survive real pipelines. (Preprint; treat as suggestive, not settled.)
- **Replication-crisis analog:** this field is too young to have base rates, but it displays the classic early-field pattern — one influential positive anchor, a wave of positive extensions, and the first realistic-setting test already softening the result.

---

## 4. Comprehensive Bias & Methodology Assessment

*The heart of the review. Applying GRADE for the corpus and the relevant domain checklists.*

**Evidence hierarchy placement.** The academic core is a **single controlled experiment on a proxy outcome (Tier ≈ 2–3 analog) plus preprints**; the entire business-outcome and market-size claim set is **cross-sectional vendor telemetry and surveys (Tier 6) with undisclosed or conflicted sponsorship.** GRADE therefore **starts Low** for the commercial question (observational/vendor-dominated), Moderate for the narrow proxy-metric question (one good experiment).

**Selection / sampling (per toolkit §2).** GEO-BENCH validation used **one** live engine (Perplexity, N=200); generalization to ChatGPT/Gemini/AI Overviews is assumption, and Princeton-type findings show **only ~11% of cited domains overlap across engines** — so single-engine results are weak evidence for the others. Vendor local studies sample **multi-location brands**, not solo SMBs — the exact population the strategy targets is under-sampled (indirectness).

**Funding / conflict of interest (toolkit §3) — the dominant flaw.** Nearly every operational statistic — 45% consumer AI-adoption, 1.2%-of-local-businesses-cited, conversion-lift, "brand mentions drive citations" — is produced by firms **selling** GEO/AI-visibility tools (Ahrefs, Semrush, SOCi, Yext, Uberall, Profound, BrightLocal). This is the textbook sponsor-favorable-conclusion setup (Cochrane's meta-finding: industry funding ≈1.3–1.4× more sponsor-favorable). The **ICML 2026 position paper independently names "undisclosed commercial influence"** as a systemic problem. Genuinely non-conflicted sources are the minority: **Pew Research** (rigorous panel — 18% of searches showed an AI summary; only ~1% click summary links), **Cloudflare** (network-level crawl-to-referral ratios), and the academic papers (though several authors have industry affiliations). *Rule of thumb for this corpus: any GEO statistic from a GEO vendor is a marketing claim until independently confirmed.*

**Publication bias (toolkit §4).** Severe and structural. The published/preprinted GEO literature is **almost uniformly positive** ("GEO works, here's how"); there is essentially **no "GEO didn't work" study** — because neither vendors nor method-authors are incentivized to publish nulls. The one non-positive result (SAGEO's degradation finding) is an unreviewed preprint. Classic file-drawer signature.

**Measurement & confounding (toolkit §5).** Two decisive problems: (1) **Proxy outcome** — the anchor measures position-adjusted word count in a *generated answer*, not real citations at scale, clicks, or revenue; construct validity for "business visibility" is weak. (2) **The attribution chain (AI mention → visit → conversion) is unmeasured by anyone** — every source calls ROI a "black box." (3) **Confounding by brand size** — big-brand/authority bias plausibly *causes* both higher citation and the appearance that "optimization worked"; observational correlations like "unlinked brand mentions correlate with citations (r≈0.66)" are confounded by brand prominence and cannot support a causal "do GEO → get cited" claim.

**Corpus-level GRADE (the backbone of the verdict):**
- *"Content techniques raise proxy visibility in controlled settings"* → **MODERATE** (one good peer-reviewed experiment + open data; downgraded by single-engine validation and the realistic-setting degradation signal).
- *"GEO reliably increases real citations on production engines"* → **LOW** (contested/volatile citation stats, cross-engine non-transfer, SAGEO degradation, vendor dominance).
- *"GEO produces measurable revenue/ROI for local SMBs"* → **VERY LOW** (no primary data, unmeasured attribution, entirely vendor-sourced, brand-size confounding).

---

## 5. Contradictory Evidence & Nuance

Steelmanning the case *against* "just do GEO and you'll win AI answers":

- **Retrieval vs. synthesis (Wan et al., peer-reviewed).** At the stage that decides whether you're *considered at all*, LLMs weight relevance and largely ignore the authority styling GEO adds. GEO's gains are downstream of getting retrieved — it won't rescue content the engine never pulls.
- **The democratization claim conflicts with the field.** The anchor's marquee finding (rank-5 **+115%**, "GEO helps underdogs") sits against strong observational signals of **big-brand bias** (2509.08919) and only ~1.2% of local businesses being cited. Reconciliation/boundary condition: GEO likely helps you rank *within* an already-retrieved candidate set (synthesis), but **getting into the set is gated by brand authority/entity presence** (selection) — where small/niche players lose. So the "underdog wins" result is real *inside the lab's candidate set* and misleading as a market promise.
- **Realistic pipelines degrade the effect (SAGEO, preprint).** Add retrieval+reranking+schema and the techniques "often degrade performance." The 40% may be a benchmark artifact.
- **The citation channel is unreliable (Liu; FAccT).** ~half of AI citations don't support their statements, and a large share of answers are parametric with no citation — optimizing "being cited" optimizes a leaky, sometimes-absent surface.
- **Earned vs. owned media tension.** 2509.08919 finds AI overwhelmingly favors *third-party earned* media over *brand-owned* content — which undercuts a "generate your own optimized pages" thesis; yet **Yext's local data claims 86% of local AI citations are brand-controlled.** Genuine unresolved contradiction, plausibly a **general-vs-local boundary**: general/informational answers favor earned media; local "who's good near me" answers lean on GBP/listings/reviews (brand-adjacent). Either way, **page-generation alone is insufficient** — off-site entity/review/directory presence matters at least as much.
- **Market timing counter-signals.** AI-Overview coverage *declined from its mid-2025 peak*, and transactional "near me" queries still overwhelmingly return the Google map pack (AIO on only ~15% of local-intent queries, Whitespark — rigorous). The near-term local opportunity is in *AI assistants* (ChatGPT/Perplexity/Gemini) and informational queries, **not** Google AIO on head "near me" terms.
- **Is the contradictory evidence itself strong?** Partly. Wan, Liu, FAccT, and the ICML position paper are peer-reviewed and solid. SAGEO and the earned-media study are preprints (suggestive). No false balance: the *pro* case has one strong peer-reviewed anchor; the *con* case has several peer-reviewed methodological checks plus the first realistic-setting failure. The net is not "GEO is fake" — it's "GEO's proven effect is narrow, on a proxy, at the synthesis stage, and unproven for revenue."

---

## Phase 3 — Verdict & Audit Trail

> ### 🔒 Evidence-Strength Verdict
>
> **Overall certainty: LOW** for the claim that actually underwrites this business (GEO → AI citations → SMB revenue); **MODERATE** for the narrow technical claim (content craft raises proxy visibility).
>
> **The claim as supported by evidence:** *Adding quotations, statistics, and citations to already-relevant, retrievable content measurably increases that content's prominence in AI-generated answers on the GEO-BENCH proxy metric, and held up on 200 Perplexity queries — while keyword stuffing does not transfer from SEO.* Everything beyond that — that these gains survive real retrieval pipelines, transfer across engines, reach local/niche businesses, or convert to revenue — is **Low-to-Very-Low certainty and dominated by conflicted vendor sources.**
>
> **Calibrated language:** GEO's content-craft effect is **likely/probable** on proxy metrics; its production-engine and cross-engine effect is **suggestive/contested**; its **business-ROI is insufficiently evidenced** (a black box everyone acknowledges). The rise of AI in local discovery is **likely real** (Pew + BrightLocal + Cloudflare converge directionally) but its magnitude is **vendor-inflated**.
>
> **What single piece of future evidence would most change this:** an *independent (non-vendor), pre-registered field experiment* that optimizes real business pages, measures citation-rate on live ChatGPT/Perplexity/Gemini, AND tracks downstream conversions vs. a matched control. None exists. Your own fleet is the cheapest place to run an N-of-1 version of it.

**Search Audit Trail**
- **Searched:** 2026-07-11 | **Repositories/indexes:** Google Scholar, Semantic Scholar, arXiv (cs.IR/cs.CL), ACM DL, Hugging Face Datasets, GitHub, PROSPERO/Cochrane/Epistemonikos (existing-review check), Retraction Watch (anchor check); plus prior-gathered Pew, Cloudflare, BrightLocal, SOCi, Ahrefs, Semrush, Yext, Uberall, Adobe, Similarweb, SaaS-Capital/ChartMogul.
- **Representative queries:** "GEO generative engine optimization Cite Sources Quotation Statistics keyword stuffing results"; "GEO systematic review PROSPERO Epistemonikos"; ""GEO: Generative Engine Optimization" retraction"; "GEO replication critique arxiv 2026 commercial value"; "GEO-bench huggingface github"; direct fetches of arXiv 2311.09735, 2511.20867, 2509.08919, 2606.12439, 2602.12187.
- **Inclusion:** 2023–2026; peer-reviewed CS/IR prioritized; named industry studies admitted but bias-flagged; English.
- **Retrieved & verified:** 5 peer-reviewed papers (GEO/KDD24, Liu/EMNLP23, Wan/ACL24, FAccT25, Position/ICML26), ~8 preprints, 3 open datasets, ~10 vendor studies (flagged).
- **Sought but not found/verified:** any systematic review of GEO (none exists); any independent field study linking GEO to revenue (none); open data linking AI citations to conversions (none); a "GEO didn't work" null study (none — file-drawer). Exact per-method decimals in the anchor are approximate (automated table extraction). E-GEO's abstract does **not** support the "impression doesn't translate to commercial value" claim circulating in secondary sources — dropped.
- **Retraction check:** run on the anchor (Aggarwal et al.) — none found. Preprints not indexed in Retraction Watch.
