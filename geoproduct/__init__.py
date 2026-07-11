"""GeoProduct — AI Search Visibility tools.

scan: crawl your web presence, score how AI engines see you
page: generate structured-data-rich landing pages AI engines can cite
monitor: track your business in AI-generated answers over time
"""

from .scan import GEOScanner, GEOScanResult
from .page import PageGenerator, DriverPage
from .monitor import AnswerMonitor, CitationResult

__all__ = [
    "GEOScanner",
    "GEOScanResult",
    "PageGenerator",
    "DriverPage",
    "AnswerMonitor",
    "CitationResult",
]
