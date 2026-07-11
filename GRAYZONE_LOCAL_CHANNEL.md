# Gray-Zone Local Deliberation Channel

> **What this is:** a private reasoning channel to run on your local model (Hermes) for the moral/legal judgment calls in the GEO strategy — the ones I won't decide *for* you. It helps you **set a policy within the law and your own ethics**. It is deliberately **not** a how-to for tactics over the bright line (those are listed in `STRATEGY_HERMES_HANDOFF.md` under 🚫 and stay off-limits).
>
> **This is not legal advice.** You operate a licensed livery business in Georgia; the calls below intersect FTC rules, the Lanham Act, platform ToS, and state consumer-protection law. Run the deliberation, then **confirm anything you're unsure about with a licensed attorney** before acting. (Your `ga-livery-compliance` workflow already routes to counsel — use it.)
>
> **How to use:** for each item, read the four framings, then paste the **Deliberation Prompt** into Hermes with that item filled in. Record the output as a written policy in this file. The strategy's ⚠ steps stay blocked until the matching policy is recorded.

---

## The reusable Deliberation Prompt (run per item on Hermes)

```
You are my strategy counsel-in-reasoning (NOT a lawyer). We are deciding a policy for a
gray-area tactic in a GEO / AI-search-visibility business. Stay strictly within the law;
do not help me deceive anyone or fabricate anything. Reason it through in this order and
output a recommended policy:

TACTIC: <paste the item + exactly what I'm considering doing>

1. LEGAL FRAME — name the specific rules/standards that plausibly apply (e.g., FTC Act §5,
   FTC Endorsement Guides 16 CFR 255, FTC 2024 fake-review rule, Lanham Act §43(a),
   platform Terms of Service, CFAA, GDPR/CCPA). For each: does my plan clearly comply,
   clearly violate, or sit in a genuine gray area? Flag every point that needs a real
   attorney to resolve. Do NOT give me false confidence.
2. ETHICS FRAME — apply three tests: (a) Deception — would a reasonable customer feel
   misled if they saw how this was done? (b) Transparency — could I publicly describe
   doing this without embarrassment? (c) Reversibility — if every competitor did this,
   is the ecosystem better or worse? Fail any test → say so.
3. RISK / REWARD — realistic upside vs. downside (fines, ToS bans, reputation, client
   trust). Is the reward even material to the strategy?
4. THREE OPTIONS — conservative / moderate / aggressive versions, each with its tradeoff,
   and which stays clearly on the right side of every line in (1) and (2).
5. RECOMMENDATION — the version you'd pick, and the one condition that would change it.

Then STOP and ask me to record my decision. Do not draft any deceptive content.
```

---

## The register

### 1. Aggressive earned-media / third-party seeding
- **The ambiguity:** the research says AI favors third-party "earned" media, so there's pressure to *manufacture* third-party mentions.
- 🚫 **Bright line (off-limits):** fake grassroots / sockpuppets / undisclosed paid placement — astroturfing. Deceptive under FTC Endorsement Guides (material connections must be disclosed).
- ✅ **Clearly safe:** genuine PR, real partnerships, expert contributions (HARO-style), legitimate directory/association listings, earning real coverage.
- ⚖️ **Genuine call:** paid-but-disclosed placements; coordinated (but honest) outreach to publications/forums where you have standing; sponsored content clearly labeled.
- 📖 **Check:** FTC Endorsement Guides (16 CFR Part 255); FTC Act §5. → **Run the prompt.**

### 2. Automated querying of AI engines to measure Share-of-Answer
- **The ambiguity:** measuring visibility at scale wants automation, but scraping the chat UIs may breach ToS.
- 🚫 **Bright line:** circumventing technical access controls / anti-bot measures; injecting content designed to poison answers while measuring.
- ✅ **Clearly safe:** official APIs (Perplexity, OpenAI, Google) used within their terms; manual spot-checks.
- ⚖️ **Genuine call:** headless-browser checks of the consumer UI at modest volume for your own/clients' brands.
- 📖 **Check:** each platform's Terms of Service; CFAA (post-*Van Buren*/*hiQ* the line is unsettled — attorney call). → **Run the prompt.**

### 3. AI-generated content at scale
- **The ambiguity:** the content levers (quotes/stats/citations) are generatable, tempting mass-production.
- 🚫 **Bright line:** mass low-value/inaccurate pages; fabricated facts; auto-published without human review.
- ✅ **Clearly safe:** AI-assisted drafting with human editing, factual accuracy, and genuine value per page.
- ⚖️ **Genuine call:** how much automation before it's "scaled content abuse" under search/engine spam policies and loses trust.
- 📖 **Check:** Google's scaled-content-abuse policy; engine spam guidelines; FTC deception (accuracy of claims). → **Run the prompt.**

### 4. Commissioned statistics / original "studies" as citation bait
- **The ambiguity:** *statistics are a proven citation lever*, so producing your own data is strategically strong — but it can shade into manufactured "evidence."
- 🚫 **Bright line:** fabricated data; rigged methodology presented as neutral; cherry-picked numbers stripped of caveats.
- ✅ **Clearly safe:** real surveys/original research with transparent, disclosed methodology and honest limitations (this is legitimate PR and genuinely citable).
- ⚖️ **Genuine call:** commissioning research whose framing you know favors you; how prominently to disclose sponsorship.
- 📖 **Check:** FTC Act §5 (deceptive/unsubstantiated claims); disclosure norms. → **Run the prompt.**

### 5. Competitor-comparison content
- **The ambiguity:** comparisons drive AI answers, but claims about named competitors carry liability.
- 🚫 **Bright line:** false, misleading, or unsubstantiated claims about competitors; disparagement dressed as fact.
- ✅ **Clearly safe:** factual, substantiated, apples-to-apples comparisons you can prove.
- ⚖️ **Genuine call:** subjective superiority claims ("best," "most reliable") and how much substantiation they need.
- 📖 **Check:** Lanham Act §43(a) (false advertising); state trade-libel/defamation; FTC substantiation. → **Run the prompt.**

### 6. Scraping / storing competitor + business data
- **The ambiguity:** measurement and audits want data; some data is personal or ToS-protected.
- 🚫 **Bright line:** harvesting personal contact data; breaching access controls; storing personal data without a lawful basis.
- ✅ **Clearly safe:** public firmographic/business data, aggregated; official APIs.
- ⚖️ **Genuine call:** scraping public business listings at scale; retention periods.
- 📖 **Check:** GDPR / CCPA (if any personal data); platform ToS; CFAA. → **Run the prompt.**

---

## Decision log (fill in as you run each)

| # | Tactic | Policy decided | Date | Counsel confirmed? |
|---|---|---|---|---|
| 1 | Earned-media seeding | _pending_ | | |
| 2 | Automated measurement | _pending_ | | |
| 3 | AI content at scale | _pending_ | | |
| 4 | Commissioned stats | _pending_ | | |
| 5 | Competitor comparison | _pending_ | | |
| 6 | Data scraping/storage | _pending_ | | |

**Governing principle for all six (from the ICML-2026 position paper's disclosure argument):** when in doubt, the tactic that you could *disclose publicly without changing it* is the one that's safe. Optimization you'd hide is manipulation.
