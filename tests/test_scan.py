"""Tests for GEOScanner."""
import pytest
from geoproduct.scan import GEOScanner
from geoproduct.models import GEOScanResult


class TestGEOScanner:
    """Test the GEO scanner scoring and recommendation logic."""

    def test_empty_html_scores_low(self):
        scanner = GEOScanner()
        score = scanner._compute_visibility_score(
            html="<html></html>",
            markdown="",
            business_name="Test Biz",
            query="test services",
        )
        assert score["total"] < 30
        assert not score["has_structured_data"]
        assert not score["has_authority_pages"]

    def test_schema_org_detected(self):
        scanner = GEOScanner()
        html = """
        <html><head>
        <script type="application/ld+json">
        {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "Test Biz"}
        </script>
        </head><body>
        <h1>Test Biz</h1>
        <p>About Test Biz — we provide test services in Atlanta GA.</p>
        <a href="/about">About</a>
        <a href="/contact">Contact</a>
        <a href="/privacy">Privacy Policy</a>
        </body></html>
        """
        score = scanner._compute_visibility_score(
            html=html,
            markdown="",
            business_name="Test Biz",
            query="test services Atlanta",
        )
        assert score["has_structured_data"]
        assert score["has_schema_org"]
        assert score["breakdown"]["structured_data"] == 25

    def test_authority_signals_detected(self):
        scanner = GEOScanner()
        html = """
        <html><body>
        <h1>Test Biz</h1>
        <p>Welcome. <a href="/about">About us</a>.
        <a href="/contact">Contact us</a>.
        <a href="/privacy-policy">Privacy Policy</a>.
        </body></html>
        """
        score = scanner._compute_visibility_score(
            html=html, markdown="", business_name="Test Biz", query="test"
        )
        assert score["has_authority_pages"]

    def test_citation_signals_missing(self):
        scanner = GEOScanner()
        html = "<html><body><p>Just some text</p></body></html>"
        score = scanner._compute_visibility_score(
            html=html, markdown="", business_name="Test Biz", query="test"
        )
        assert not score["has_citation_signals"]

    def test_freshness_from_dates(self):
        scanner = GEOScanner()
        html = "<html><body><p>Updated 2026-07-01</p></body></html>"
        score = scanner._compute_visibility_score(
            html=html, markdown="", business_name="Test Biz", query="test"
        )
        # Should detect current-year date
        assert score["breakdown"]["content_freshness"] >= 10

    def test_recommendations_for_low_score(self):
        scanner = GEOScanner()
        score = {
            "total": 20,
            "has_structured_data": False,
            "has_authority_pages": False,
            "has_citation_signals": False,
            "breakdown": {
                "structured_data": 5,
                "authority_signals": 5,
                "citation_signals": 0,
                "content_freshness": 5,
                "keyword_density": 2,
                "page_depth": 2,
            },
        }
        recs = scanner._generate_recommendations(score, pages_crawled=1, business_name="Test Biz")
        assert len(recs) >= 4  # Multiple issues should produce multiple recommendations

    def test_no_recommendations_for_high_score(self):
        scanner = GEOScanner()
        score = {
            "total": 85,
            "has_structured_data": True,
            "has_authority_pages": True,
            "has_citation_signals": True,
            "breakdown": {
                "structured_data": 25,
                "authority_signals": 20,
                "citation_signals": 20,
                "content_freshness": 15,
                "keyword_density": 10,
                "page_depth": 10,
            },
        }
        recs = scanner._generate_recommendations(score, pages_crawled=10, business_name="Test Biz")
        assert len(recs) == 1  # Only the "all good" recommendation
        assert "well-optimized" in recs[0].lower()

    def test_result_to_dict(self):
        result = GEOScanResult(
            business_name="Test Biz",
            url="https://example.com",
            ai_visibility_score=75.5,
            recommendations=["Fix X", "Add Y"],
        )
        d = result.to_dict()
        assert d["business_name"] == "Test Biz"
        assert d["ai_visibility_score"] == 75.5
        assert len(d["recommendations"]) == 2
