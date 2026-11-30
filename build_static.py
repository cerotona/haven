"""Render the HAVEN Flask routes as a GitHub Pages artifact."""

from argparse import ArgumentParser
from pathlib import Path
import re
import shutil

from app import app


PROJECT_ROOT = Path(__file__).resolve().parent
PAGES = {
    "/": Path("index.html"),
    "/about": Path("about/index.html"),
    "/contact": Path("contact/index.html"),
    "/donate": Path("donate/index.html"),
    "/privacy": Path("privacy/index.html"),
}
STATIC_ASSETS = ("site.css", "home.js")


def _normalize_base_path(base_path: str) -> str:
    if base_path in ("", "/"):
        return ""
    if not re.fullmatch(r"/[A-Za-z0-9._-]+", base_path):
        raise ValueError("base path must be empty or one normalized absolute path segment")
    return base_path


def _reset_output_directory(output_dir: Path) -> None:
    resolved_output = output_dir.resolve()
    protected_paths = {Path("/").resolve(), Path.home().resolve(), PROJECT_ROOT.resolve()}
    if resolved_output in protected_paths:
        raise ValueError("refusing to replace a protected output directory")
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True)


def build_site(output_dir: Path, base_path: str) -> None:
    """Render every public route and copy its local assets into ``output_dir``."""
    normalized_base_path = _normalize_base_path(base_path)
    output_dir = Path(output_dir)
    _reset_output_directory(output_dir)

    with app.test_client() as client:
        for route, relative_output in PAGES.items():
            response = client.get(route, environ_overrides={"SCRIPT_NAME": normalized_base_path})
            if response.status_code != 200:
                raise RuntimeError(f"{route} returned HTTP {response.status_code}")
            destination = output_dir / relative_output
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(response.get_data(as_text=True), encoding="utf-8")

    static_output = output_dir / "static"
    static_output.mkdir()
    for asset_name in STATIC_ASSETS:
        shutil.copy2(PROJECT_ROOT / "static" / asset_name, static_output / asset_name)
    (output_dir / ".nojekyll").write_text("", encoding="utf-8")


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("dist"))
    parser.add_argument("--base-path", default="")
    arguments = parser.parse_args()
    build_site(arguments.output, arguments.base_path)


if __name__ == "__main__":
    main()
