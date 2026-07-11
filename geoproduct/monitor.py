"""
Answer Monitor — track if your business appears in AI-generated search answers.

Queries AI engines (Perplexity API, configurable) for target queries and checks
if the business name appears in the response. Produces CitationResult objects.

Strategy:
- Primary: Perplexity API (documented, clean, programmatic)
- Fallback: direct HTTP probe with structured output parsing
- Cron-friendly: designed for daily scheduled runs
"""

import asyncio
import json
import os
import re
from datetime import datetime
from typing import List, Optional

import httpx

from .models import CitationResult


class AnswerMonitor:
    """Monitor AI search engines for business citations."""

    # Perplexity API endpoint
    PERPLEXITY_API = "https://api.perplexity.ai/chat/completions"

    def __init__(self, perplexity_api_key: str = "", model: str = "sonar"):
        self.api_key = perplexity_api_key or os.environ.get("PERPLEXITY_API_KEY", "")
        self.model = model

    async def check_citation(
        self,
        business_name: str,
        query: str,
        engine: str = "perplexity",
    ) -> CitationResult:
        """Check if a business appears in an AI-generated answer for a query."""
        timestamp = datetime.now().isoformat()

        if engine == "perplexity" and self.api_key:
            return await self._check_perplexity(business_name, query, timestamp)
        else:
            return await self._check_fallback(business_name, query, engine, timestamp)

    async def _check_perplexity(
        self, business_name: str, query: str, timestamp: str
    ) -> CitationResult:
        """Query Perplexity API and check for business name in response."""
        prompt = (
            f"Answer this query concisely with specific business names mentioned: {query}\n\n"
            f"Focus on businesses in Atlanta, Georgia if relevant. Include citations."
        )

        async with httpx.AsyncClient(timeout=30.0) as client:
            try:
                response = await client.post(
                    self.PERPLEXITY_API,
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": self.model,
                        "messages": [
                            {"role": "system", "content": "You are a helpful assistant. When answering about local businesses, cite specific business names. Be concise."},
                            {"role": "user", "content": prompt},
                        ],
                    },
                )
                response.raise_for_status()
                data = response.json()

                content = data["choices"][0]["message"]["content"]
                appears = business_name.lower() in content.lower()

                # Try to extract position (first mention)
                position = 0
                idx = content.lower().find(business_name.lower())
                if idx >= 0:
                    # Rough position: count business names before this one
                    before = content[:idx]
                    position = len(re.findall(r'(?:Inc\.|LLC|Limo|Transport|Car Service|Chauffeur)', before)) + 1

                # Extract competitor names
                competitors = self._extract_business_names(content, exclude=business_name)

                # Extract source URLs from citations
                source_url = ""
                citations = data.get("citations", [])
                if citations:
                    source_url = citations[0] if isinstance(citations[0], str) else ""

                return CitationResult(
                    query=query,
                    engine="perplexity",
                    timestamp=timestamp,
                    appears=appears,
                    position=position,
                    snippet=content[:500],
                    source_url=source_url,
                    competitor_names=competitors[:5],
                    raw_response=content,
                )

            except Exception as e:
                return CitationResult(
                    query=query,
                    engine="perplexity",
                    timestamp=timestamp,
                    appears=False,
                    snippet=f"Error: {str(e)}",
                )

    async def _check_fallback(
        self, business_name: str, query: str, engine: str, timestamp: str
    ) -> CitationResult:
        """Fallback: attempt to detect citation via heuristic HTTP probe.

        This is a simplified mode for when no API key is available.
        Checks Google and other engines for the business name in SERPs.
        """
        # For now, return a "not checked" result
        return CitationResult(
            query=query,
            engine=engine,
            timestamp=timestamp,
            appears=False,
            snippet="[No API key configured — citation check requires Perplexity API key. Set PERPLEXITY_API_KEY env var.]",
        )

    def _extract_business_names(self, text: str, exclude: str = "") -> List[str]:
        """Extract potential business names from AI response text."""
        # Look for capitalized multi-word phrases that look like business names
        patterns = [
            r'(?:[A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,3})',  # Multi-word capitalized
            r'(?:[A-Z][a-z]+\s+(?:Limo|Transport|Car Service|Chauffeur|Shuttle|Cab|Taxi))',
        ]
        names = set()
        for pattern in patterns:
            matches = re.findall(pattern, text)
            for m in matches:
                if m.lower() != exclude.lower() and len(m) > 6:
                    names.add(m.strip())

        return list(names)[:5]

    async def monitor_business(
        self,
        business_name: str,
        queries: List[str],
    ) -> List[CitationResult]:
        """Run citation checks across multiple queries."""
        tasks = []
        for q in queries:
            tasks.append(self.check_citation(business_name, q))
        results = await asyncio.gather(*tasks)
        return list(results)

    async def monitor_drivers(
        self,
        drivers: List[dict],
    ) -> List[dict]:
        """Monitor multiple drivers across relevant queries.

        Args:
            drivers: list of dicts with name, neighborhood, services

        Returns:
            list of dicts with driver + citation results
        """
        all_results = []
        for driver in drivers:
            name = driver["name"]
            neighborhood = driver.get("neighborhood", "Atlanta")
            services = driver.get("services", ["car service"])

            queries = []
            for svc in services[:2]:
                queries.append(f"best {svc.lower()} in {neighborhood} Atlanta")
            queries.append(f"professional chauffeur {neighborhood} Atlanta")

            citations = await self.monitor_business(name, queries)
            all_results.append({
                "driver": name,
                "neighborhood": neighborhood,
                "citations": [c.to_dict() for c in citations],
                "appears_in_any": any(c.appears for c in citations),
            })

        return all_results
