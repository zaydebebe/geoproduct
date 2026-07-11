"""
Open Answer Engine — a self-hosted, open-source proxy for AI search answer engines
(ChatGPT / Perplexity), assembled from open parts:

    open web search (ddgs / SearXNG)  ->  our Crawl4AI crawler  ->  LOCAL LLM (LM Studio)

Zero proprietary APIs, no paid keys; nothing leaves the machine except the open web
search itself. Used to produce a repeatable Share-of-Answer signal for GEO monitoring.

PROXY CAVEAT: this measures what a *local open answer engine* would say — NOT what the
real ChatGPT / Perplexity cite. Treat it as a directional internal signal, not ground truth.
"""

import asyncio
import json
import os
import re
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from typing import List

LMS_API = os.environ.get("LMS_API", "http://127.0.0.1:1234/v1")
DEFAULT_MODEL = os.environ.get("ANSWER_MODEL", "qwen3.6-35b-a3b-uncensored-hauhaucs-aggressive")


@dataclass
class AnswerResult:
    query: str
    answer: str = ""
    businesses: List[str] = field(default_factory=list)
    appears: bool = False
    competitors: List[str] = field(default_factory=list)
    sources: List[str] = field(default_factory=list)
    error: str = ""


def web_search(query: str, max_results: int = 5) -> List[dict]:
    """Open web search. Uses a self-hosted SearXNG if SEARXNG_URL is set, else ddgs (DuckDuckGo)."""
    searxng = os.environ.get("SEARXNG_URL")
    if searxng:
        url = f"{searxng.rstrip('/')}/search?q={urllib.parse.quote(query)}&format=json"
        with urllib.request.urlopen(url, timeout=20) as r:
            data = json.load(r)
        return [
            {"title": x.get("title", ""), "href": x.get("url", ""), "body": x.get("content", "")}
            for x in data.get("results", [])[:max_results]
        ]
    try:
        from ddgs import DDGS  # maintained package name
    except ImportError:
        from duckduckgo_search import DDGS  # legacy name
    with DDGS() as ddgs:
        return list(ddgs.text(query, max_results=max_results))


async def crawl_pages(urls: List[str], per_url_timeout: int = 25) -> List[tuple]:
    """Fetch pages with OUR Crawl4AI crawler for richer context. Degrades gracefully on any failure."""
    from crawl4ai import AsyncWebCrawler, CrawlerRunConfig

    out = []
    try:
        async with AsyncWebCrawler() as crawler:
            for u in urls:
                try:
                    res = await asyncio.wait_for(
                        crawler.arun(u, config=CrawlerRunConfig()), timeout=per_url_timeout
                    )
                    md = (res.markdown or "")[:2000]
                    if md:
                        out.append((u, md))
                except Exception:
                    continue
    except Exception:
        pass
    return out


def synthesize(query: str, context: str, model: str = DEFAULT_MODEL) -> str:
    """Local LLM (LM Studio) answers like an AI search engine and returns strict JSON."""
    system = (
        "You are a local-business recommendation assistant, like an AI search answer engine. "
        "Using ONLY the provided web context, answer the question by naming up to 8 specific real "
        "businesses you would recommend, best first. Return STRICT JSON and nothing else: "
        '{"answer": "<2-3 sentences>", "businesses": ["Business Name", ...]}. '
        "If the context names no relevant businesses, return an empty list."
    )
    user = f"Question: {query}\n\nWeb context:\n{context}\n\nRespond with JSON only. /no_think"
    payload = json.dumps(
        {
            "model": model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "temperature": 0.3,
            "max_tokens": 3000,  # reasoning models spend tokens "thinking" before the answer
            "stream": False,
        }
    ).encode()
    req = urllib.request.Request(
        LMS_API + "/chat/completions", data=payload, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=240) as r:
        return json.load(r)["choices"][0]["message"]["content"]


def parse_answer(content: str) -> tuple:
    """Lenient JSON extraction from model output (models sometimes wrap JSON in prose/code fences)."""
    content = re.sub(r"<think>.*?</think>", "", content, flags=re.DOTALL).strip()  # reasoning models
    m = re.search(r"\{.*\}", content, re.DOTALL)
    if m:
        try:
            d = json.loads(m.group(0))
            businesses = [str(b).strip() for b in d.get("businesses", []) if str(b).strip()]
            return str(d.get("answer", "")).strip(), businesses
        except Exception:
            pass
    return content.strip(), []


async def answer_query(
    query: str,
    business_name: str = "Grand Fleet Logistics",
    model: str = DEFAULT_MODEL,
    crawl: bool = True,
) -> AnswerResult:
    """Run one query through the open answer engine and detect whether the business appears."""
    res = AnswerResult(query=query)
    try:
        hits = web_search(query, max_results=5)
    except Exception as e:
        res.error = f"search failed: {e}"
        return res
    res.sources = [h.get("href", "") for h in hits if h.get("href")]

    ctx_parts = [f"[{h.get('title','')}] {h.get('body','')} ({h.get('href','')})" for h in hits]
    if crawl and res.sources:
        for url, md in await crawl_pages(res.sources[:2]):
            ctx_parts.append(f"[PAGE {url}]\n{md}")
    context = "\n\n".join(ctx_parts)[:8000]

    for _ in range(2):  # reasoning models occasionally spend the whole budget thinking -> retry once
        try:
            content = synthesize(query, context, model=model)
        except Exception as e:
            res.error = f"synthesis failed (is LM Studio up with '{model}'?): {e}"
            return res
        res.answer, res.businesses = parse_answer(content)
        if res.businesses or res.answer:
            break
    # Brand-key match (integrity audit fix): the distinctive first tokens of the
    # name, word-boundary matched. The old bidirectional substring test produced
    # false positives — a business named "Logistics"/"Grand" matched "Grand Fleet
    # Logistics", and one false positive flips a rare-event 0/10 test to "working".
    _generic = {"the", "llc", "inc", "co", "company", "services", "service",
                "transportation", "limousine", "limo", "car", "chauffeur", "atlanta"}
    _words = [w for w in re.findall(r"[a-z0-9]+", business_name.lower()) if w not in _generic]
    _key = " ".join(_words[:2]) if _words else business_name.lower()
    _key_re = re.compile(r"\b" + re.escape(_key) + r"\b")

    def _match(name: str) -> bool:
        return bool(_key_re.search(name.lower()))

    res.appears = any(_match(b) for b in res.businesses) or bool(_key_re.search(res.answer.lower()))
    res.competitors = [b for b in res.businesses if not _match(b)]
    return res
