import importlib.util
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path


class AttributeCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        for name in ("href", "src", "action"):
            value = attributes.get(name)
            if value:
                self.urls.append((tag, name, value))


class StaticBuildTest(unittest.TestCase):
    def test_build_site_exports_routes_assets_and_pages_safe_urls(self):
        module_spec = importlib.util.find_spec("build_static")
        self.assertIsNotNone(module_spec, "build_static.py must provide the Pages exporter")
        from build_static import build_site

        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory)
            build_site(output, "/haven")

            expected_files = (
                "index.html",
                "about/index.html",
                "contact/index.html",
                "donate/index.html",
                "privacy/index.html",
                "static/site.css",
                "static/home.js",
                ".nojekyll",
            )
            for relative_path in expected_files:
                with self.subTest(relative_path=relative_path):
                    self.assertTrue((output / relative_path).is_file())

            html_files = sorted(output.rglob("*.html"))
            self.assertEqual(len(html_files), 5)
            collected_urls = []
            for html_file in html_files:
                body = html_file.read_text(encoding="utf-8")
                self.assertNotIn("localhost", body)
                self.assertNotIn("127.0.0.1", body)
                parser = AttributeCollector()
                parser.feed(body)
                collected_urls.extend(parser.urls)
                for tag, attribute, url in parser.urls:
                    with self.subTest(file=html_file.name, tag=tag, attribute=attribute, url=url):
                        if url.startswith("/"):
                            self.assertTrue(url == "/haven" or url.startswith("/haven/"))

            url_values = [url for _, _, url in collected_urls]
            self.assertIn("https://formspree.io/f/mqpqvgpl", url_values)
            self.assertIn("https://gofund.me/af45cc892", url_values)
            self.assertTrue(any(url.startswith("https://d4416cc3.sibforms.com/") for url in url_values))

    def test_build_site_rejects_unsafe_base_paths(self):
        module_spec = importlib.util.find_spec("build_static")
        self.assertIsNotNone(module_spec, "build_static.py must provide the Pages exporter")
        from build_static import build_site

        for base_path in ("haven", "/haven/", "/nested/path", "//haven", "/ha ven"):
            with self.subTest(base_path=base_path), tempfile.TemporaryDirectory() as directory:
                with self.assertRaises(ValueError):
                    build_site(Path(directory), base_path)

    def test_pages_release_contract(self):
        project_root = Path(__file__).resolve().parents[1]
        workflow_path = project_root / ".github" / "workflows" / "pages.yml"
        self.assertTrue(workflow_path.is_file(), "Pages workflow must exist")

        workflow = workflow_path.read_text(encoding="utf-8")
        required_workflow_fragments = (
            "actions/checkout@v7",
            "actions/setup-python@v7",
            "cache: pip",
            "python -m unittest discover -s tests -v",
            "python build_static.py --output dist --base-path /haven",
            "actions/configure-pages@v6",
            "actions/upload-pages-artifact@v5",
            "path: dist",
            "actions/deploy-pages@v5",
            "contents: read",
            "pages: write",
            "id-token: write",
            "cancel-in-progress: false",
        )
        for fragment in required_workflow_fragments:
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, workflow)

        test_position = workflow.index("python -m unittest discover -s tests -v")
        build_position = workflow.index("python build_static.py --output dist --base-path /haven")
        upload_position = workflow.index("actions/upload-pages-artifact@v5")
        deploy_position = workflow.index("actions/deploy-pages@v5")
        self.assertLess(test_position, build_position)
        self.assertLess(build_position, upload_position)
        self.assertLess(upload_position, deploy_position)

        readme = (project_root / "README.md").read_text(encoding="utf-8")
        required_readme_fragments = (
            "https://cerotona.github.io/haven/",
            "python build_static.py --output dist --base-path /haven",
            "Formspree",
            "Brevo",
            "git revert",
            "93b9728",
        )
        for fragment in required_readme_fragments:
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, readme)


if __name__ == "__main__":
    unittest.main()
