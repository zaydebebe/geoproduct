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
    repeat = 1
    if "--repeat" in sys.argv:
        repeat = int(sys.argv[sys.argv.index("--repeat") + 1])
    queries = QUERIES[:limit]

    print(f">> engine: open answer-engine (proxy) | model: {DEFAULT_MODEL} | crawl: {crawl}")
    print(f">> target: {target!r} | {len(queries)} queries x {repeat} run(s)\n")

    rows = []
    soa = 0.0
    leaderboard = Counter()  # total mentions across all queries x runs
    for i, q in enumerate(queries, 1):
        hits, errs, named = 0, 0, Counter()
        for _ in range(repeat):
            r = await answer_query(q, business_name=target, crawl=crawl)
            if r.error:
                errs += 1
                continue
            if r.appears:
                hits += 1
            for b in r.businesses:
                leaderboard[b.strip()] += 1
                named[b.strip()] += 1
        soa += hits / repeat
        mark = "APPEARS" if hits else ("absent" if errs < repeat else "ERROR")
        top = ", ".join(n for n, _ in named.most_common(6)) or ("—" if errs < repeat else "(errors)")
        rows.append((i, q, f"{mark} {hits}/{repeat}", top))
        print(f"{i:2}. {q}\n    [{target}] {mark} {hits}/{repeat} runs | named: {top}\n", flush=True)

    print(f"\n=== Share-of-Answer for {target!r} (proxy, avg of {repeat} run(s)): {soa:.1f}/{len(queries)} ===\n")
    print(f"| # | Query | {target} (hits/{repeat}) | Top businesses named |")
    print("|---|---|---|---|")
    for i, q, s, c in rows:
        print(f"| {i} | {q} | {s} | {c} |")

    print(f"\n=== Leaderboard — avg appearances per 10 queries (across {repeat} run(s)) ===")
    for name, cnt in leaderboard.most_common(20):
        print(f"  {cnt / repeat:4.1f}/10  {name}  (raw {cnt}/{repeat * len(queries)})")


if __name__ == "__main__":
    asyncio.run(main())
