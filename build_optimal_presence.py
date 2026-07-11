"""
Build Grand Fleet Logistics' optimal AI-visibility presence (Phase-B deliverable).

Generates GEO-optimized pages that implement the empirically-proven levers
(FAQPage schema, cited statistics, LocalBusiness JSON-LD, semantic HTML, crawlable
links, answer-shaped content) targeting the exact query intents the *real* engines
reward — mirroring how the current winners (Cooper Global, EarthTran, Chauffeurs Lane,
White Glove) get cited.

TRUTH RULES (see GRAYZONE_LOCAL_CHANNEL.md bright lines):
- Real, citable industry statistics only.
- Business-specific facts (phone, license #, fleet, real customer reviews) are left as
  [PLACEHOLDER]. Fill them with TRUE data before publishing. Do NOT fabricate reviews
  or claims.

Output: output/optimal/{index,about,faq}.html
Run:    PYTHONPATH=. python build_optimal_presence.py
"""

import json
import os
from pathlib import Path

from geoproduct.page import FAQItem, generate_faq_page

BIZ = "Grand Fleet Logistics"
CITY = "Atlanta"
STATE = "GA"
# Canonical domain is a GEO signal — set GF_DOMAIN to switch (e.g. https://grandfleets.cc).
DOMAIN = os.environ.get("GF_DOMAIN", "https://grandfleets.com").rstrip("/")
PHONE = "[PLACEHOLDER — real booking phone]"
LICENSE = "[PLACEHOLDER — GA limousine carrier certificate #]"
NEIGHBORHOODS = "Buckhead, Midtown, Downtown, Sandy Springs, and the greater Atlanta metro"

# Real, citable statistic (verify + keep current before publishing).
ATL_STAT = (
    "Hartsfield-Jackson Atlanta International Airport (ATL) is the world's busiest "
    "airport, serving over 100 million passengers a year "
    "(source: Airports Council International / ATL)."
)


def local_business_schema() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": BIZ,
        "description": (
            f"{BIZ} is a professional black car and chauffeured transportation service in "
            f"{CITY}, {STATE}, specializing in airport transfers to Hartsfield-Jackson (ATL), "
            f"corporate travel, and executive ground transportation across {NEIGHBORHOODS}."
        ),
        "url": DOMAIN,
        "telephone": PHONE,
        "areaServed": {"@type": "City", "name": f"{CITY}, {STATE}"},
        "address": {
            "@type": "PostalAddress",
            "addressLocality": CITY,
            "addressRegion": STATE,
            "addressCountry": "US",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": 33.7490, "longitude": -84.3880},
        "makesOffer": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s}}
            for s in [
                "Airport transfers to/from Hartsfield-Jackson (ATL)",
                "Executive & corporate car service",
                "Hourly / as-directed chauffeur service",
                "Event & group transportation",
                "24/7 black car service",
            ]
        ],
    }


PAGE_CSS = (
    "body{font-family:system-ui,-apple-system,sans-serif;max-width:820px;margin:0 auto;"
    "padding:2rem;line-height:1.6;color:#1a1a1a}h1{font-size:2rem}h2{font-size:1.35rem;"
    "margin-top:2rem;border-bottom:2px solid #D4AF37;padding-bottom:.3rem}nav a{margin-right:1rem}"
    ".stat{background:#faf7ec;border-left:3px solid #D4AF37;padding:.75rem 1rem;margin:1rem 0}"
    "footer{margin-top:3rem;border-top:1px solid #ddd;padding-top:1rem;color:#777;font-size:.9rem}"
)


def _shell(title: str, desc: str, canonical: str, schema: dict, body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{desc}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{canonical}">
    <script type="application/ld+json">
{json.dumps(schema, indent=2)}
    </script>
    <style>{PAGE_CSS}</style>
</head>
<body>
    <nav><a href="/">Home</a><a href="/about">About</a><a href="/faq">FAQ</a></nav>
{body}
    <footer>
        <p>{BIZ} &mdash; {CITY}, {STATE}. Licensed Georgia limousine carrier ({LICENSE}). Available 24/7: <strong>{PHONE}</strong>.</p>
        <p>[PLACEHOLDER: add 3&ndash;5 real, verifiable client reviews here + on Google Business Profile, BBB, and Birdeye &mdash; review presence is how competitors get cited.]</p>
    </footer>
</body>
</html>"""


def index_html() -> str:
    body = f"""    <header>
        <h1>{BIZ} &mdash; {CITY} Black Car &amp; Chauffeur Service</h1>
        <p>{BIZ} provides professional black car, chauffeured SUV, and executive ground
        transportation across {NEIGHBORHOODS}, with 24/7 airport transfers to and from
        Hartsfield-Jackson Atlanta International Airport (ATL).</p>
    </header>
    <div class="stat">{ATL_STAT} {BIZ} specializes in reliable, on-time transfers to and from ATL for travelers and executives.</div>
    <section>
        <h2>Services</h2>
        <ul>
            <li><strong>Airport car service (ATL):</strong> flight-tracked pickups and drop-offs to Hartsfield-Jackson.</li>
            <li><strong>Executive &amp; corporate transportation:</strong> black car service for business travel and corporate accounts.</li>
            <li><strong>Hourly / as-directed:</strong> a dedicated chauffeur for meetings, events, and multi-stop days.</li>
            <li><strong>Event &amp; group transportation:</strong> weddings, conferences, and nights out.</li>
            <li><strong>24/7 availability:</strong> {BIZ} operates around the clock across metro {CITY}.</li>
        </ul>
    </section>
    <section>
        <h2>Service areas</h2>
        <p>{BIZ} serves {NEIGHBORHOODS}, with airport transfers to and from ATL. Primary
        neighborhoods include <strong>Buckhead, Midtown, and Downtown Atlanta</strong>.</p>
    </section>
    <section>
        <h2>Why {BIZ}</h2>
        <p>{BIZ} is a licensed Georgia limousine carrier ({LICENSE}), fully insured, with
        professional chauffeurs and a maintained fleet. Book 24/7 at {PHONE}.</p>
    </section>"""
    return _shell(
        f"{BIZ} | {CITY} Black Car, Airport &amp; Chauffeur Service (ATL)",
        f"{BIZ}: professional {CITY} black car and chauffeur service. 24/7 airport transfers to Hartsfield-Jackson (ATL), executive and corporate transportation across Buckhead, Midtown, and Downtown.",
        f"{DOMAIN}/",
        local_business_schema(),
        body,
    )


def about_html() -> str:
    schema = dict(local_business_schema(), **{"@type": "Organization"})
    body = f"""    <header><h1>About {BIZ}</h1></header>
    <section>
        <p>{BIZ} is a {CITY}, {STATE} black car and chauffeured transportation company
        serving business and leisure travelers across metro Atlanta. We focus on
        punctual, professional, and discreet ground transportation &mdash; from airport
        transfers to executive corporate travel.</p>
        <div class="stat">{ATL_STAT}</div>
        <h2>Coverage</h2>
        <p>{NEIGHBORHOODS}, including airport transfers to and from Hartsfield-Jackson (ATL).</p>
        <h2>Licensing &amp; insurance</h2>
        <p>{BIZ} operates as a licensed Georgia limousine carrier ({LICENSE}) and is fully
        insured. [PLACEHOLDER: years in business, fleet size/vehicle types, team.]</p>
        <h2>Contact</h2>
        <p>Reservations and dispatch, 24/7: <strong>{PHONE}</strong>.</p>
    </section>"""
    return _shell(
        f"About {BIZ} | {CITY} Chauffeur &amp; Black Car Company",
        f"About {BIZ}, a licensed {CITY} black car and chauffeur company serving Buckhead, Midtown, Downtown, and ATL airport.",
        f"{DOMAIN}/about",
        schema,
        body,
    )


FAQS = [
    FAQItem(
        "What is the best black car service to ATL airport?",
        f"<p>{BIZ} provides professional black car and chauffeured SUV service to and from "
        f"Hartsfield-Jackson Atlanta International Airport (ATL). {ATL_STAT} Our chauffeurs "
        f"track your flight and provide on-time pickups across {NEIGHBORHOODS}. Book 24/7 at {PHONE}.</p>",
    ),
    FAQItem(
        "Do you offer reliable airport car service in Buckhead?",
        f"<p>Yes. {BIZ} provides scheduled and on-demand airport car service between Buckhead "
        f"and Hartsfield-Jackson (ATL), with flight tracking and professional chauffeurs.</p>",
    ),
    FAQItem(
        "Do you offer 24-hour car service in Atlanta?",
        f"<p>Yes &mdash; {BIZ} operates 24/7 for airport transfers, corporate travel, and events "
        f"across metro {CITY}, including late-night and early-morning ATL departures.</p>",
    ),
    FAQItem(
        "How much does a black car from Buckhead to the airport cost?",
        f"<p>Rates depend on vehicle class, timing, and stops. Contact {BIZ} at {PHONE} for an "
        f"exact quote. [PLACEHOLDER: publish real starting rates once confirmed &mdash; transparent "
        f"pricing improves both conversion and AI-answer citations.]</p>",
    ),
    FAQItem(
        "Do you provide executive and corporate transportation in Atlanta?",
        f"<p>Yes. {BIZ} offers executive black car and corporate account service for business "
        f"travel, roadshows, and client transportation across {CITY}, with billing and dedicated support.</p>",
    ),
    FAQItem(
        "What areas of Atlanta do you serve?",
        f"<p>{BIZ} serves {NEIGHBORHOODS}, with airport transfers to and from ATL. Core "
        f"neighborhoods include Buckhead, Midtown, and Downtown Atlanta.</p>",
    ),
    FAQItem(
        "What vehicles are in your fleet?",
        f"<p>[PLACEHOLDER: list real vehicle types &mdash; e.g., black sedans, executive SUVs, "
        f"sprinter vans &mdash; with capacities. Specific, verifiable fleet detail is a strong "
        f"citation signal.]</p>",
    ),
    FAQItem(
        "Are you licensed and insured?",
        f"<p>Yes. {BIZ} operates as a licensed Georgia limousine carrier ({LICENSE}) and carries "
        f"full commercial insurance.</p>",
    ),
    FAQItem(
        "Do you offer hourly or as-directed chauffeur service?",
        f"<p>Yes. {BIZ} provides hourly / as-directed service with a dedicated chauffeur for "
        f"meetings, events, and multi-stop itineraries across {CITY}.</p>",
    ),
    FAQItem(
        "How do I book a car with Grand Fleet Logistics?",
        f"<p>Call or text {BIZ} at {PHONE}, available 24/7. [PLACEHOLDER: add an online booking link.]</p>",
    ),
]


def main():
    out = Path("output/optimal")
    out.mkdir(parents=True, exist_ok=True)
    pages = {
        "index.html": index_html(),
        "about.html": about_html(),
        "faq.html": generate_faq_page(
            BIZ,
            CITY,
            FAQS,
            canonical=f"{DOMAIN}/faq",
            intro=f"Common questions about {BIZ}, {CITY} black car and chauffeur service.",
        ),
    }
    for name, html in pages.items():
        (out / name).write_text(html)
        print(f"wrote {out / name}  ({len(html):,} bytes)")
    print(f"\n{len(pages)} optimal pages generated. Fill every [PLACEHOLDER] with real data before publishing.")


if __name__ == "__main__":
    main()
