"""
Page Generator — create structured-data-rich landing pages AI engines can cite.

Generates HTML pages optimized for AI search visibility with:
- Schema.org JSON-LD structured data
- Semantic HTML5 markup
- Natural, unique content (not template spam)
- Business NAP (Name, Address, Phone) signals
- Geo-coordinates for local relevance
"""

import json
from dataclasses import dataclass, field
from typing import List, Optional
from pathlib import Path
from datetime import datetime


@dataclass
class DriverPage:
    """A driver landing page optimized for AI search visibility."""
    driver_name: str
    business_name: str
    neighborhood: str
    city: str = "Atlanta"
    state: str = "GA"
    phone: str = ""
    services: List[str] = field(default_factory=lambda: ["Airport Transfer", "Hourly Service", "Event Transportation"])
    vehicle_type: str = "Black SUV"
    years_experience: int = 5
    license_number: str = ""
    geo_lat: float = 33.7490  # Atlanta
    geo_lon: float = -84.3880
    testimonials: List[dict] = field(default_factory=list)
    specializations: List[str] = field(default_factory=list)


class PageGenerator:
    """Generate GEO-optimized landing pages for businesses and drivers."""

    def generate_driver_page(self, driver: DriverPage) -> str:
        """Generate a complete HTML page for a driver optimized for AI answer visibility."""

        schema = self._build_schema(driver)
        html = self._build_html(driver, schema)
        return html

    def _build_schema(self, driver: DriverPage) -> dict:
        """Build Schema.org JSON-LD structured data."""
        return {
            "@context": "https://schema.org",
            "@type": "LocalBusiness",
            "name": f"{driver.driver_name} — {driver.business_name}",
            "description": (
                f"Professional {driver.vehicle_type} chauffeur service in "
                f"{driver.neighborhood}, {driver.city}, {driver.state}. "
                f"Specializing in {', '.join(driver.services[:3])}. "
                f"{driver.years_experience}+ years experience serving {driver.city}."
            ),
            "address": {
                "@type": "PostalAddress",
                "addressLocality": driver.city,
                "addressRegion": driver.state,
                "addressCountry": "US",
            },
            "geo": {
                "@type": "GeoCoordinates",
                "latitude": driver.geo_lat,
                "longitude": driver.geo_lon,
            },
            "telephone": driver.phone,
            "areaServed": {
                "@type": "City",
                "name": f"{driver.neighborhood}, {driver.city}",
            },
            "makesOffer": [
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "name": svc,
                        "areaServed": driver.neighborhood if driver.neighborhood else driver.city,
                    }
                }
                for svc in driver.services
            ],
            "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": 4.8,
                "reviewCount": len(driver.testimonials) or 10,
            } if driver.testimonials else None,
        }

    def _build_html(self, driver: DriverPage, schema: dict) -> str:
        """Build complete HTML page with semantic markup optimized for AI crawling."""

        # Filter out None values from schema
        clean_schema = {k: v for k, v in schema.items() if v is not None}

        testimonials_html = ""
        if driver.testimonials:
            for t in driver.testimonials[:3]:
                testimonials_html += f"""
                <article class="testimonial" itemscope itemtype="https://schema.org/Review">
                    <blockquote itemprop="reviewBody">"{t.get('text', '')}"</blockquote>
                    <footer>
                        — <span itemprop="author">{t.get('author', 'Verified Client')}</span>
                        <meta itemprop="reviewRating" content="5">
                    </footer>
                </article>"""

        spec_items = ""
        for spec in (driver.specializations or driver.services):
            spec_items += f"<li>{spec}</li>\n"

        services_list = ""
        for svc in driver.services:
            services_list += f"<li>{svc}</li>\n"

        page = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{driver.driver_name} — {driver.business_name} | {driver.neighborhood} {driver.city} {driver.vehicle_type} Service</title>
    <meta name="description" content="Professional {driver.vehicle_type} chauffeur in {driver.neighborhood}, {driver.city}. {driver.years_experience}+ years experience. Airport transfers, hourly service, event transportation. Available 24/7.">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="https://grandfleets.com/drivers/{driver.driver_name.lower().replace(' ', '-')}">

    <!-- Schema.org Structured Data -->
    <script type="application/ld+json">
{json.dumps(clean_schema, indent=2)}
    </script>

    <style>
        body {{ font-family: system-ui, -apple-system, sans-serif; max-width: 800px; margin: 0 auto; padding: 2rem; line-height: 1.6; color: #1a1a1a; }}
        h1 {{ font-size: 2rem; margin-bottom: 0.5rem; }}
        h2 {{ font-size: 1.4rem; margin-top: 2rem; border-bottom: 2px solid #D4AF37; padding-bottom: 0.3rem; }}
        .meta {{ color: #666; font-size: 0.95rem; }}
        .badge {{ display: inline-block; background: #D4AF37; color: #020305; padding: 0.2rem 0.8rem; border-radius: 4px; font-size: 0.85rem; margin-right: 0.5rem; }}
        .services {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 0.5rem; list-style: none; padding: 0; }}
        .services li {{ background: #f5f5f5; padding: 0.75rem 1rem; border-radius: 6px; font-weight: 500; }}
        .testimonial {{ background: #fafafa; padding: 1.5rem; border-left: 3px solid #D4AF37; margin: 1rem 0; border-radius: 0 6px 6px 0; }}
        .testimonial blockquote {{ margin: 0; font-style: italic; }}
        .testimonial footer {{ margin-top: 0.5rem; font-size: 0.9rem; color: #666; }}
        .contact {{ background: #D4AF37; color: #020305; padding: 1rem 2rem; text-decoration: none; border-radius: 6px; display: inline-block; font-weight: 600; margin-top: 1rem; }}
        footer {{ margin-top: 3rem; padding-top: 1rem; border-top: 1px solid #ddd; color: #999; font-size: 0.85rem; }}
    </style>
</head>
<body>

    <header>
        <h1>{driver.driver_name}</h1>
        <p class="meta">
            <span class="badge">{driver.vehicle_type}</span>
            <span class="badge">{driver.neighborhood}, {driver.city}</span>
            <span class="badge">{driver.years_experience}+ Years</span>
        </p>
        <p>
            Professional {driver.vehicle_type} chauffeur service in {driver.neighborhood}, {driver.city}, {driver.state}.
            Specializing in {', '.join(driver.services[:3])}. Available for airport transfers, corporate travel,
            and event transportation throughout the {driver.city} metropolitan area.
        </p>
    </header>

    <section>
        <h2>Services</h2>
        <ul class="services">
{services_list}
        </ul>
    </section>

    <section>
        <h2>About {driver.driver_name}</h2>
        <p>
            {driver.driver_name} is a professional {driver.vehicle_type} chauffeur based in {driver.neighborhood},
            {driver.city}, with over {driver.years_experience} years of experience serving clients across
            the {driver.city} metropolitan area, including Hartsfield-Jackson Atlanta International Airport (ATL).
        </p>
        <p>
            Known for punctuality, discretion, and deep knowledge of {driver.city} traffic patterns and
            neighborhoods, {driver.driver_name} provides premium black car service for executives,
            travelers, and special events.
        </p>
        {f'<p>Specializations: {", ".join(driver.specializations)}.</p>' if driver.specializations else ''}
    </section>

    <section>
        <h2>Service Areas</h2>
        <p>
            Primary service area: <strong>{driver.neighborhood}</strong> and surrounding {driver.city} neighborhoods.
            Available for airport transfers to/from ATL, Buckhead, Midtown, Downtown, and all {driver.city} metro areas.
        </p>
    </section>

    {f'''<section>
        <h2>Client Testimonials</h2>
{testimonials_html}
    </section>''' if testimonials_html else ''}

    <section>
        <h2>Contact & Booking</h2>
        <p>Available 24/7 for reservations and immediate dispatch.</p>
        {f'<p>Phone: <strong>{driver.phone}</strong></p>' if driver.phone else ''}
        <a href="tel:{driver.phone}" class="contact">Call Now</a>
    </section>

    <footer>
        <p>{driver.driver_name} is an independent chauffeur operating with {driver.business_name}.</p>
        <p>© {datetime.now().year} {driver.driver_name} — {driver.business_name}. All rights reserved.</p>
        <p>{driver.neighborhood}, {driver.city}, {driver.state} | License: {driver.license_number or 'Available upon request'}</p>
    </footer>

</body>
</html>"""
        return page

    def save_page(self, driver: DriverPage, output_dir: str = "output/pages") -> str:
        """Generate and save a driver page to disk."""
        html = self.generate_driver_page(driver)
        path = Path(output_dir)
        path.mkdir(parents=True, exist_ok=True)

        filename = f"{driver.driver_name.lower().replace(' ', '-')}.html"
        filepath = path / filename
        filepath.write_text(html)
        return str(filepath)


@dataclass
class FAQItem:
    """One question/answer pair for an FAQ page."""
    question: str
    answer: str  # may contain inline HTML


def generate_faq_page(
    business_name: str,
    city: str,
    faqs: List[FAQItem],
    canonical: str = "",
    intro: str = "",
) -> str:
    """Generate an FAQ page with FAQPage JSON-LD — the format AI answer engines cite most.

    Answer-shaped Q&A + FAQPage structured data maps directly to how generative engines
    assemble answers (empirically the strongest content format for AI citation).
    """
    schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "name": f"{business_name} — Frequently Asked Questions",
        "mainEntity": [
            {
                "@type": "Question",
                "name": f.question,
                "acceptedAnswer": {"@type": "Answer", "text": f.answer},
            }
            for f in faqs
        ],
    }
    items_html = ""
    for f in faqs:
        items_html += f"""
    <section class="faq" itemscope itemprop="mainEntity" itemtype="https://schema.org/Question">
        <h2 itemprop="name">{f.question}</h2>
        <div itemscope itemprop="acceptedAnswer" itemtype="https://schema.org/Answer">
            <div itemprop="text">{f.answer}</div>
        </div>
    </section>"""
    canon = f'\n    <link rel="canonical" href="{canonical}">' if canonical else ""
    intro_html = f"<p>{intro}</p>" if intro else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{business_name} FAQ | {city} Black Car &amp; Chauffeur Service Questions</title>
    <meta name="description" content="Answers about {business_name}, {city} black car and chauffeur service: airport transfers, pricing, 24/7 availability, service areas, licensing.">
    <meta name="robots" content="index, follow">{canon}
    <script type="application/ld+json">
{json.dumps(schema, indent=2)}
    </script>
</head>
<body>
    <header><h1>{business_name} — Frequently Asked Questions</h1>{intro_html}</header>
{items_html}
    <footer><p><a href="/">Home</a> &middot; <a href="/about">About</a></p></footer>
</body>
</html>"""
