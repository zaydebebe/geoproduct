"""
GeoProduct CLI — AI Search Visibility command-line tool.

Commands:
  scan      Crawl a business website and score AI visibility
  page      Generate a GEO-optimized landing page for a driver/business
  monitor   Check if a business appears in AI-generated answers
  serve     Run as an API server (planned)
"""

import asyncio
import json
import sys
from pathlib import Path

import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from .scan import GEOScanner
from .page import PageGenerator, DriverPage
from .monitor import AnswerMonitor

console = Console()


@click.group()
@click.version_option(version="0.1.0", prog_name="geoproduct")
def main():
    """GeoProduct — AI Search Visibility tools.

    Scan your web presence, generate AI-citable landing pages,
    and monitor your business in AI-generated answers.
    """
    pass


@main.command()
@click.argument("url")
@click.option("--name", "-n", required=True, help="Business name")
@click.option("--query", "-q", default="", help="Target query keywords")
@click.option("--max-pages", default=10, help="Max pages to crawl")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def scan(url, name, query, max_pages, output_json):
    """Crawl a business website and score AI search visibility."""
    async def run():
        scanner = GEOScanner(max_pages=max_pages)
        result = await scanner.scan(url, name, query)

        if output_json:
            console.print_json(json.dumps(result.to_dict()))
        else:
            console.print("")
            console.print(Panel.fit(
                f"[bold gold3]{result.business_name}[/bold gold3]\n"
                f"[dim]{result.url}[/dim]",
                title="GEO Visibility Scan"
            ))

            # Score gauge
            score_color = "green" if result.ai_visibility_score >= 70 else "yellow" if result.ai_visibility_score >= 40 else "red"
            bar = "█" * int(result.ai_visibility_score / 5) + "░" * (20 - int(result.ai_visibility_score / 5))
            console.print(f"\n[bold]AI Visibility Score:[/bold] [{score_color}]{result.ai_visibility_score}/100[/{score_color}]")
            console.print(f"[{score_color}]{bar}[/{score_color}]")

            # Details table
            table = Table(title="Scan Details")
            table.add_column("Metric", style="bold")
            table.add_column("Value")

            table.add_row("Pages Crawled", str(result.pages_crawled))
            table.add_row("Stop Reason", result.stop_reason)
            table.add_row("Confidence", f"{result.confidence:.1%}")
            table.add_row("Structured Data", "✓" if result.has_structured_data else "✗")
            table.add_row("Schema.org", "✓" if result.has_schema_org else "✗")
            table.add_row("Authority Pages", "✓" if result.has_authority_pages else "✗")
            table.add_row("Citation Signals", "✓" if result.has_citation_signals else "✗")
            table.add_row("Content Freshness", f"~{result.content_freshness_days} days")

            console.print(table)

            # Recommendations
            if result.recommendations:
                console.print("\n[bold]Recommendations:[/bold]")
                for i, rec in enumerate(result.recommendations, 1):
                    console.print(f"  {i}. {rec}")

            console.print("")

    asyncio.run(run())


@main.command()
@click.option("--name", "-n", required=True, help="Business or professional name")
@click.option("--business", "-b", default="", help="Parent company name (optional)")
@click.option("--type", "-t", "biz_type", default="LocalBusiness", help="Schema.org business type (LocalBusiness, ProfessionalService, Restaurant, Hotel, etc.)")
@click.option("--neighborhood", default="", help="Primary service area or neighborhood")
@click.option("--city", default="", help="City")
@click.option("--state", default="", help="State (2-letter code)")
@click.option("--phone", default="", help="Contact phone")
@click.option("--vehicle", default="", help="Vehicle type (for transportation) or product type")
@click.option("--experience", default=5, help="Years in business")
@click.option("--services", default="", help="Comma-separated services or products")
@click.option("--specializations", default="", help="Comma-separated specializations")
@click.option("--output-dir", default="output/pages", help="Output directory for HTML files")
def page(name, business, biz_type, neighborhood, city, state, phone, vehicle, experience, services, specializations, output_dir):
    """Generate a GEO-optimized landing page for any business or professional."""
    generator = PageGenerator()

    driver = DriverPage(
        driver_name=name,
        business_name=business or name,
        neighborhood=neighborhood or "",
        city=city or "",
        state=state or "",
        phone=phone,
        vehicle_type=vehicle or "",
        years_experience=experience,
        services=[s.strip() for s in services.split(",")] if services else [],
        specializations=[s.strip() for s in specializations.split(",")] if specializations else [],
        testimonials=[],
    )

    path = generator.save_page(driver, output_dir)
    console.print(f"\n[bold green]✓[/bold green] Page generated: [bold]{path}[/bold]")
    console.print(f"  Name: {name}")
    if neighborhood:
        console.print(f"  Area: {neighborhood}, {city} {state}")
    if services:
        console.print(f"  Services: {', '.join(driver.services)}")


@main.command()
@click.option("--name", "-n", required=True, help="Business name to check")
@click.option("--query", "-q", required=True, multiple=True, help="Search queries (repeatable)")
@click.option("--api-key", default="", help="Perplexity API key (or set PERPLEXITY_API_KEY env)")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def monitor(name, query, api_key, output_json):
    """Check if a business appears in AI-generated answers."""
    async def run():
        m = AnswerMonitor(perplexity_api_key=api_key)
        results = await m.monitor_business(name, list(query))

        if output_json:
            data = {
                "business": name,
                "results": [r.to_dict() for r in results],
                "appears_in_any": any(r.appears for r in results),
            }
            console.print_json(json.dumps(data))
        else:
            console.print(f"\n[bold]AI Answer Monitor — {name}[/bold]\n")

            table = Table(title="Citation Check Results")
            table.add_column("Query", style="bold")
            table.add_column("Appears")
            table.add_column("Engine")
            table.add_column("Competitors")

            for r in results:
                status = "[green]✓ YES[/green]" if r.appears else "[red]✗ NO[/red]"
                competitors = ", ".join(r.competitor_names[:3]) if r.competitor_names else "—"
                table.add_row(r.query[:60], status, r.engine, competitors)

            console.print(table)

            appears_count = sum(1 for r in results if r.appears)
            console.print(f"\n[bold]Summary:[/bold] {appears_count}/{len(results)} queries contain '{name}'")

    asyncio.run(run())


@main.command()
@click.option("--name", "-n", required=True, help="Business name")
@click.option("--url", "-u", required=True, help="Business website URL")
@click.option("--query", "-q", default="", help="Target query")
@click.option("--perplexity-key", default="", help="Perplexity API key")
def full(name, url, query, perplexity_key):
    """Run a full scan + monitor cycle for a business."""
    async def run():
        # Step 1: Scan
        console.print("[bold]Step 1: Scanning web presence...[/bold]")
        scanner = GEOScanner(max_pages=10)
        scan_result = await scanner.scan(url, name, query)

        console.print(f"  Score: [bold]{scan_result.ai_visibility_score}/100[/bold]")
        console.print(f"  Pages: {scan_result.pages_crawled}")
        console.print(f"  Issues: {len(scan_result.recommendations)}")

        # Step 2: Monitor (if API key available)
        if perplexity_key or "PERPLEXITY_API_KEY" in __import__('os').environ:
            console.print("\n[bold]Step 2: Checking AI answer visibility...[/bold]")
            monitor_queries = [
                f"best {name}",
                f"{name} {query or 'services'}",
                f"professional chauffeur {name}",
            ]
            m = AnswerMonitor(perplexity_api_key=perplexity_key)
            citations = await m.monitor_business(name, monitor_queries)

            for c in citations:
                status = "✓ FOUND" if c.appears else "✗ not found"
                console.print(f"  {c.query[:50]}: {status}")
        else:
            console.print("\n[dim]Step 2: Skipped (no Perplexity API key)[/dim]")

        # Summary
        console.print(f"\n[bold green]Scan complete.[/bold green] {name}: {scan_result.ai_visibility_score}/100")

    asyncio.run(run())


if __name__ == "__main__":
    main()
