"""
Run the 10 E0 queries through the open (self-hosted) answer engine and print a
Share-of-Answer table. This is a PROXY for the real ChatGPT/Perplexity.

Prereqs: LM Studio server running with the 35B loaded (lms server start; lms load ...).
Usage:
    python run_e0_baseline.py            # with Crawl4AI page fetching (slower, richer)
    python run_e0_baseline.py --no-crawl # snippets only (faster)
    python run_e0_baseline.py --limit 1  # smoke-test on the first query
"""

import asyncio
import sys

from geoproduct.answer_engine import answer_query, DEFAULT_MODEL

QUERIES = [
    "best black car service to ATL airport",
    "reliable airport car service in Buckhead Atlanta",
    "luxury car service Atlanta for business travel",
    "best chauffeur service Atlanta GA",
    "Atlanta airport limo service",
    "executive car service Atlanta GA",
    "24 hour car service Atlanta",
    "private car service Midtown Atlanta",
    "corporate transportation Atlanta",
    "best limo service to Hartsfield-Jackson",
]


async def main():
    from collections import Counter

    crawl = "--no-crawl" not in sys.argv
    limit = len(QUERIES)
    if "--limit" in sys.argv:
        limit = int(sys.argv[sys.argv.index("--limit") + 1])
    target = "Grand Fleet Logistics"
    if "--target" in sys.argv:
        target = sys.argv[sys.argv.index("--target") + 1]
    queries = QUERIES[:limit]

    print(f">> engine: open answer-engine (proxy) | model: {DEFAULT_MODEL} | crawl: {crawl}")
    print(f">> target company: {target!r} | {len(queries)} queries\n")

    rows = []
    appears = 0
    leaderboard = Counter()
    for i, q in enumerate(queries, 1):
        r = await answer_query(q, business_name=target, crawl=crawl)
        for b in r.businesses:
            leaderboard[b.strip()] += 1
        if r.error:
            status = f"ERROR: {r.error}"
        elif r.appears:
            status = "APPEARS"
            appears += 1
        else:
            status = "absent"
        named = ", ".join(r.businesses[:6]) if r.businesses else ("—" if not r.error else "")
        rows.append((i, q, status, named))
        print(f"{i:2}. {q}\n    [{target}] {status} | named: {named}\n", flush=True)

    print(f"\n=== Share-of-Answer for {target!r} (open proxy): {appears}/{len(queries)} ===\n")
    print(f"| # | Query | {target} | Businesses named |")
    print("|---|---|---|---|")
    for i, q, s, c in rows:
        print(f"| {i} | {q} | {s} | {c} |")

    print(f"\n=== Leaderboard — most AI-recommended businesses across {len(queries)} queries ===")
    for name, cnt in leaderboard.most_common(15):
        print(f"  {cnt:2}/{len(queries)}  {name}")


if __name__ == "__main__":
    asyncio.run(main())
