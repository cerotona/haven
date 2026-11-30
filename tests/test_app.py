import os
import unittest
from unittest.mock import patch

from app import app, create_app


class HavenRoutesTest(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_homepage_uses_the_three_pillar_positioning(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True).lower()
        self.assertIn("brain health", body)
        self.assertIn("tea-derived energy", body)
        self.assertIn("hydration-focused formula", body)
        self.assertIn("juice concentrate", body)
        self.assertIn("green tea extract", body)
        self.assertIn("coconut water", body)
        self.assertIn('href="/contact"', body)

    def test_homepage_launch_list_links_to_the_hosted_signup_form(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        signup_url = (
            "https://d4416cc3.sibforms.com/serve/"
            "MUIFAGRLm_krgjFuyYzLJ78fqPqIYbU96QnsQC5EivJEjPE5Rtg9eaGUtmaFcgwrnDsU-"
            "W551makJqpXYP7hjRJNPV8fTcW_hDb1QJq4sD_3if8m5AsZwX3vNXKEE3glDigq_"
            "XmZGxRbcEZwn4V5W12kmafnxjHJQBpnA__rqbqMtsCEz4fwoEBfTFk2UUIkaj-"
            "K4kwFyJ-Z4VFsGA=="
        )
        self.assertEqual(body.count(f'href="{signup_url}"'), 3)
        self.assertNotIn("data-launch-preview", body)
        self.assertNotIn('id="launch-preview"', body)

    def test_homepage_primary_navigation_includes_the_launch_list(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        navigation = body.split('<nav class="nav-links"', 1)[1].split("</nav>", 1)[0]
        self.assertIn(">Launch List</a>", navigation)

    def test_about_page_explains_the_mission_without_inventing_founder_details(self):
        response = self.client.get("/about")

        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True).lower()
        self.assertIn("about the founder", body)
        self.assertIn("brain health", body)
        self.assertIn("natural vitamins and minerals", body)
        self.assertIn("juice concentrate", body)

    def test_privacy_page_explains_collection_and_choices(self):
        response = self.client.get("/privacy")

        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True).lower()
        for expected in (
            "formspree",
            "brevo",
            "name",
            "email address",
            "message",
            "access",
            "correct",
            "delete",
            "do not sell",
        ):
            with self.subTest(expected=expected):
                self.assertIn(expected, body)

    def test_every_public_page_links_to_privacy(self):
        for path in ("/", "/about", "/contact", "/donate", "/privacy"):
            with self.subTest(path=path):
                response = self.client.get(path)

                self.assertEqual(response.status_code, 200)
                self.assertIn('href="/privacy"', response.get_data(as_text=True))

    def test_public_copy_stays_at_development_stage(self):
        pages = "\n".join(
            self.client.get(path).get_data(as_text=True).lower()
            for path in ("/", "/about", "/contact", "/donate")
        )

        for unsupported in (
            "fuel your mind",
            "help you rehydrate",
            "natural vitamins. tea energy",
            "caffeine crashes",
        ):
            with self.subTest(unsupported=unsupported):
                self.assertNotIn(unsupported, pages)

        contact = self.client.get("/contact").get_data(as_text=True).lower()
        self.assertIn("does not subscribe you", contact)
        self.assertIn('href="/privacy"', contact)

    def test_contact_form_posts_reply_details_to_haven_formspree(self):
        response = self.client.get("/contact")

        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        form = body.split('<form id="contact-form"', 1)[1].split("</form>", 1)[0]
        self.assertIn('action="https://formspree.io/f/mqpqvgpl"', form)
        self.assertIn('method="post"', form.split(">", 1)[0])
        for field in ("name", "email", "message"):
            self.assertRegex(form, rf'<(?:input|textarea)\b[^>]*\bname="{field}"')
        self.assertNotIn(" disabled", form)

    def test_homepage_header_has_one_direct_contact_link(self):
        body = self.client.get("/").get_data(as_text=True)
        header = body.split("</header>", 1)[0]

        self.assertEqual(header.count('href="/contact"'), 1)

    def test_donate_link_appears_in_each_page_header(self):
        for path in ("/", "/about", "/contact"):
            with self.subTest(path=path):
                header = self.client.get(path).get_data(as_text=True).split("</header>", 1)[0]
                self.assertIn('href="/donate"', header)

    def test_donate_page_defaults_to_the_haven_fundraiser(self):
        with patch.dict(os.environ):
            os.environ.pop("HAVEN_DONATE_URL", None)
            response = create_app().test_client().get("/donate")

        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        self.assertIn('href="https://gofund.me/af45cc892"', body)
        self.assertIn("Donate on GoFundMe", body)

    def test_donate_funding_section_has_an_accessible_heading(self):
        response = self.client.get("/donate")

        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        section = body.split('aria-labelledby="funding-title"', 1)[1].split("</section>", 1)[0]
        self.assertIn('id="funding-title"', section)

    def test_donate_page_links_to_configured_gofundme(self):
        links = ("https://www.gofundme.com/f/haven-example", "https://gofund.me/haven-example")
        for url in links:
            with self.subTest(url=url), patch.dict(os.environ, {"HAVEN_DONATE_URL": url}):
                response = create_app().test_client().get("/donate")

                self.assertEqual(response.status_code, 200)
                body = response.get_data(as_text=True)
                self.assertIn(f'href="{url}"', body)
                self.assertIn("Donate on GoFundMe", body)

    def test_donate_page_handles_missing_or_invalid_gofundme_url(self):
        invalid_links = (
            "",
            "http://www.gofundme.com/f/haven-example",
            "javascript:alert(1)",
            "https://",
            "https://www.gofundme.com/",
            "https://example.com/f/haven-example",
            "https://www.gofundme.com@other.example/f/haven-example",
        )
        for url in invalid_links:
            with self.subTest(url=url), patch.dict(os.environ, {"HAVEN_DONATE_URL": url}):
                response = create_app().test_client().get("/donate")

                self.assertEqual(response.status_code, 200)
                body = response.get_data(as_text=True)
                self.assertIn("Contributions will open", body)
                self.assertNotIn("Donate on GoFundMe", body)
                self.assertNotIn('class="checkout-link"', body)
