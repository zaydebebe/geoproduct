"""
GEO Scanner — crawl a business's web presence and score AI search visibility.

Uses Crawl4AI's AdaptiveCrawler under the hood, wrapped through AdaptaCrawl patterns.
Scoring is based on factors AI engines are known to weigh:
  - structured data / schema.org presence
  - content freshness
  - authority signals (about pages, contact pages, privacy policy)
  - citation signals (business name + location in heading/schema)
  - keyword density for target queries
"""

import asyncio
import re
import json
from datetime import datetime
from typing import List, Optional
from pathlib import Path

from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
from crawl4ai.adaptive_crawler import AdaptiveCrawler, AdaptiveConfig

from .models import GEOScanResult


class GEOScanner:
    """Scan a business website and produce a GEO visibility report."""

    def __init__(self, max_pages: int = 10, confidence_threshold: float = 0.5):
        self.max_pages = max_pages
        self.confidence_threshold = confidence_threshold

    async def scan(self, url: str, business_name: str, target_query: str = "") -> GEOScanResult:
        """Run a full GEO scan on a business website.

        Uses AsyncWebCrawler for the primary page fetch (raw HTML + markdown),
        then attempts AdaptiveCrawler for multi-page depth if links are found.
        """
        query = target_query or f"{business_name} services location contact"

        async with AsyncWebCrawler() as crawler:
            config = CrawlerRunConfig()
            crawl_result = await crawler.arun(url, config=config)

        # Build combined content from HTML + markdown
        html = crawl_result.html or ""
        markdown = crawl_result.markdown or ""
        combined = f"{html}\n{markdown}"

        # Try adaptive crawl for depth (non-blocking — if it fails, use single page)
        pages_crawled = 1
        stop_reason = "single_page_scan"
        confidence = 0.5
        crawled_urls = [url]
        try:
            aconfig = AdaptiveConfig(
                max_pages=self.max_pages,
                confidence_threshold=self.confidence_threshold,
            )
            aconfig.strategy = "statistical"
            aconfig.query = query
            acrawler = AdaptiveCrawler(config=aconfig)
            crawl_state = await acrawler.digest(url, query=query)
            pages_crawled = crawl_state.total_documents
            stop_reason = "adaptive_scan"
            confidence = 0.5
            # Add any adaptive crawl depth content
            if crawl_state.coverage_shape:
                combined += f"\n{crawl_state.coverage_shape}"
        except Exception:
            pass  # Fall back to single-page scan

        # Score
        score = self._compute_visibility_score(html, markdown, business_name, query)
        recommendations = self._generate_recommendations(
            score, pages_crawled, business_name
        )

        return GEOScanResult(
            business_name=business_name,
            url=url,
            timestamp=datetime.now().isoformat(),
            ai_visibility_score=round(score["total"], 1),
            pages_crawled=pages_crawled,
            stop_reason=stop_reason,
            confidence=confidence,
            has_structured_data=score["has_structured_data"],
            has_schema_org=score["has_schema_org"],
            has_authority_pages=score["has_authority_pages"],
            has_citation_signals=score["has_citation_signals"],
            content_freshness_days=score.get("content_freshness_days", 365),
            keyword_density=score.get("keyword_density", {}),
            recommendations=recommendations,
            crawled_urls=crawled_urls,
        )

    def _compute_visibility_score(
        self, html: str, markdown: str, business_name: str, query: str
    ) -> dict:
        """Score a business's AI visibility on 0-100 based on known GEO factors."""
        content_html = html.lower()
        content_md = markdown.lower()
        combined = f"{html}\n{markdown}".lower()
        bn_lower = business_name.lower()

        # 1. Structured data / Schema.org (25 points)
        has_schema = any(tag in content_html for tag in [
            "schema.org", "application/ld+json", "itemprop",
            'itemtype', 'itemscope', 'structured data', 'json-ld'
        ])
        schema_score = 25 if has_schema else 5

        # 2. Authority pages (20 points)
        authority_signals = ["about", "contact", "privacy policy", "terms of service"]
        authority_count = sum(1 for s in authority_signals if s in combined)
        authority_score = min(20, authority_count * 5)

        # 3. Citation signals (20 points) — business name appears in headings/schema
        has_bn_heading = bool(re.search(
            rf'<h[1-3][^>]*>.*?{re.escape(bn_lower)}.*?</h[1-3]>',
            content_html
        ))
        has_bn_schema = bn_lower in content_html and "schema" in content_html
        citation_score = 20 if (has_bn_heading and has_bn_schema) else 10 if (has_bn_heading or has_bn_schema) else 0

        # 4. Content freshness (15 points) — look for dates in HTML
        date_matches = re.findall(r'(20\d{2})[-/](0[1-9]|1[0-2])', content_html)
        current_year = datetime.now().year
        fresh = any(int(m[0]) >= current_year - 1 for m in date_matches) if date_matches else False
        freshness_score = 15 if fresh else 5

        # 5. Keyword density for target query (10 points)
        keywords = business_name.split() + query.split()
        keywords = [k.lower() for k in keywords if len(k) > 3][:10]
        density = {}
        word_count = max(len(combined.split()), 1)
        for kw in keywords:
            count = combined.count(kw)
            density[kw] = round(count / word_count * 100, 2)
        keyword_score = min(10, sum(1 for v in density.values() if v > 0.05) * 2)

        # 6. Page depth / crawlability (10 points) — check for internal links
        internal_links = len(re.findall(r'href=[\"\\\']/', content_html))
        depth_score = min(10, max(2, internal_links // 2)) if internal_links > 0 else 2

        total = schema_score + authority_score + citation_score + freshness_score + keyword_score + depth_score

        return {
            "total": total,
            "has_structured_data": has_schema,
            "has_schema_org": has_schema,
            "has_authority_pages": authority_count >= 2,
            "has_citation_signals": (has_bn_heading and has_bn_schema),
            "content_freshness_days": 30 if fresh else 365,
            "keyword_density": density,
            "breakdown": {
                "structured_data": schema_score,
                "authority_signals": authority_score,
                "citation_signals": citation_score,
                "content_freshness": freshness_score,
                "keyword_density": keyword_score,
                "page_depth": depth_score,
            }
        }

    def _generate_recommendations(
        self, score: dict, pages_crawled: int, business_name: str
    ) -> List[str]:
        """Generate actionable GEO recommendations from the scan results."""
        recs = []
        breakdown = score.get("breakdown", {})

        if breakdown.get("structured_data", 0) < 15:
            recs.append("Add Schema.org JSON-LD structured data (LocalBusiness, Organization) to all pages")
            recs.append("Include business name, address, phone, and geo-coordinates in structured markup")

        if breakdown.get("authority_signals", 0) < 15:
            recs.append("Create dedicated /about, /contact, and /privacy pages with clear business information")

        if breakdown.get("citation_signals", 0) < 10:
            recs.append(f"Ensure '{business_name}' appears in H1/H2 headings and structured data on your homepage")

        if breakdown.get("content_freshness", 0) < 10:
            recs.append("Add fresh content: current year dates, recent testimonials, active blog/news section")

        if breakdown.get("keyword_density", 0) < 5:
            recs.append(f"Increase natural mentions of '{business_name}' and key service terms in page content")

        if pages_crawled < 3:
            recs.append("Improve internal linking — AI crawlers can only reach few pages. Use standard <a href> links instead of JavaScript navigation.")

        if not recs:
            recs.append("Your web presence is well-optimized for AI visibility. Monitor quarterly.")

        return recs


async def scan_business(
    url: str,
    business_name: str,
    target_query: str = "",
    max_pages: int = 10,
) -> GEOScanResult:
    """Convenience function for running a GEO scan."""
    scanner = GEOScanner(max_pages=max_pages)
    return await scanner.scan(url, business_name, target_query)
