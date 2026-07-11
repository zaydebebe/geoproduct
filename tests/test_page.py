"""Tests for PageGenerator."""
from geoproduct.page import PageGenerator, DriverPage


class TestPageGenerator:
    """Test the landing page generator for GEO compliance."""

    def test_generates_valid_html(self):
        gen = PageGenerator()
        driver = DriverPage(
            driver_name="Test Driver",
            business_name="Test Business",
            neighborhood="Test Area",
        )
        html = gen.generate_driver_page(driver)
        assert "<!DOCTYPE html>" in html
        assert "<h1>Test Driver</h1>" in html
        assert "Test Business" in html

    def test_includes_schema_org_jsonld(self):
        gen = PageGenerator()
        driver = DriverPage(
            driver_name="Test Driver",
            business_name="Test Business",
            neighborhood="Midtown",
            phone="+1-555-0100",
        )
        html = gen.generate_driver_page(driver)
        assert "application/ld+json" in html
        assert '"@type": "LocalBusiness"' in html
        assert "Test Driver" in html

    def test_includes_geo_coordinates(self):
        gen = PageGenerator()
        driver = DriverPage(
            driver_name="Test Driver",
            business_name="Test Biz",
            neighborhood="Buckhead",
            geo_lat=33.8391,
            geo_lon=-84.3789,
        )
        html = gen.generate_driver_page(driver)
        assert "GeoCoordinates" in html
        assert "33.8391" in html

    def test_includes_services(self):
        gen = PageGenerator()
        driver = DriverPage(
            driver_name="Test Driver",
            business_name="Test Biz",
            neighborhood="Downtown",
            services=["Airport Transfer", "Hourly Service"],
        )
        html = gen.generate_driver_page(driver)
        assert "Airport Transfer" in html
        assert "Hourly Service" in html

    def test_includes_testimonials(self):
        gen = PageGenerator()
        driver = DriverPage(
            driver_name="Test Driver",
            business_name="Test Biz",
            neighborhood="Midtown",
            testimonials=[
                {"author": "Client A", "text": "Great service!"},
            ],
        )
        html = gen.generate_driver_page(driver)
        assert "Great service!" in html
        assert "Client A" in html

    def test_saves_page_to_disk(self, tmp_path):
        gen = PageGenerator()
        driver = DriverPage(
            driver_name="Save Test",
            business_name="Test Biz",
            neighborhood="Buckhead",
        )
        path = gen.save_page(driver, output_dir=str(tmp_path / "pages"))
        assert path.endswith("save-test.html")

    def test_no_testimonials_section_when_empty(self):
        gen = PageGenerator()
        driver = DriverPage(
            driver_name="Test Driver",
            business_name="Test Biz",
            neighborhood="Midtown",
            testimonials=[],
        )
        html = gen.generate_driver_page(driver)
        assert "Client Testimonials" not in html
