"""Data models for GeoProduct."""

from dataclasses import dataclass, field
from typing import List, Dict, Optional
from datetime import datetime


@dataclass
class GEOScanResult:
    """Result of a GEO visibility scan."""
    business_name: str = ""
    url: str = ""
    timestamp: str = ""
    ai_visibility_score: float = 0.0  # 0-100
    pages_crawled: int = 0
    stop_reason: str = ""
    confidence: float = 0.0
    # GEO-specific metrics
    has_structured_data: bool = False
    has_schema_org: bool = False
    has_authority_pages: bool = False
    has_citation_signals: bool = False
    content_freshness_days: int = 365
    keyword_density: Dict[str, float] = field(default_factory=dict)
    recommendations: List[str] = field(default_factory=list)
    crawled_urls: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict:
        return {
            "business_name": self.business_name,
            "url": self.url,
            "timestamp": self.timestamp,
            "ai_visibility_score": self.ai_visibility_score,
            "pages_crawled": self.pages_crawled,
            "stop_reason": self.stop_reason,
            "confidence": round(self.confidence, 2),
            "has_structured_data": self.has_structured_data,
            "has_schema_org": self.has_schema_org,
            "has_authority_pages": self.has_authority_pages,
            "has_citation_signals": self.has_citation_signals,
            "content_freshness_days": self.content_freshness_days,
            "recommendations": self.recommendations,
        }


@dataclass
class CitationResult:
    """Result of checking if a business appears in AI-generated answers."""
    query: str = ""
    engine: str = ""
    timestamp: str = ""
    appears: bool = False
    position: int = 0
    snippet: str = ""
    source_url: str = ""
    competitor_names: List[str] = field(default_factory=list)
    raw_response: str = ""

    def to_dict(self) -> Dict:
        return {
            "query": self.query,
            "engine": self.engine,
            "timestamp": self.timestamp,
            "appears": self.appears,
            "position": self.position,
            "snippet": self.snippet[:200],
            "source_url": self.source_url,
            "competitors": self.competitor_names,
        }
