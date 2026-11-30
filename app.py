"""Haven Flask application."""

from os import getenv
from urllib.parse import urlsplit

from flask import Flask, render_template


DEFAULT_FUNDRAISER_URL = "https://gofund.me/af45cc892"
LAUNCH_FORM_URL = (
    "https://d4416cc3.sibforms.com/serve/"
    "MUIFAGRLm_krgjFuyYzLJ78fqPqIYbU96QnsQC5EivJEjPE5Rtg9eaGUtmaFcgwrnDsU-"
    "W551makJqpXYP7hjRJNPV8fTcW_hDb1QJq4sD_3if8m5AsZwX3vNXKEE3glDigq_"
    "XmZGxRbcEZwn4V5W12kmafnxjHJQBpnA__rqbqMtsCEz4fwoEBfTFk2UUIkaj-"
    "K4kwFyJ-Z4VFsGA=="
)


def gofundme_url(value: str) -> str:
    """Accept a full GoFundMe URL or a GoFundMe share link."""
    url = value.strip()
    if any(character.isspace() or ord(character) < 32 for character in url) or "\\" in url:
        return ""

    try:
        parsed = urlsplit(url)
    except ValueError:
        return ""

    gofundme_hosts = {"gofundme.com", "www.gofundme.com", "gofund.me"}
    if (
        parsed.scheme == "https"
        and parsed.netloc.lower() in gofundme_hosts
        and parsed.path.strip("/")
    ):
        return url
    return ""


def create_app() -> Flask:
    """Create and configure the Haven web application."""
    app = Flask(__name__)
    fundraiser_url = gofundme_url(getenv("HAVEN_DONATE_URL", DEFAULT_FUNDRAISER_URL))

    @app.get("/")
    def home():
        return render_template("index.html", launch_form_url=LAUNCH_FORM_URL)

    @app.get("/about")
    def about():
        return render_template("about.html")

    @app.get("/contact")
    def contact():
        return render_template("contact.html")

    @app.get("/donate")
    def donate():
        return render_template("donate.html", fundraiser_url=fundraiser_url)

    @app.get("/privacy")
    def privacy():
        return render_template("privacy.html")

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
