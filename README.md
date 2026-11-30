# HAVEN

The public prelaunch website for HAVEN, a tropical fruit beverage in
development with tea-derived caffeine and coconut water. The live site is
published at <https://cerotona.github.io/haven/>.

## Run locally

1. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Start the development server:

   ```bash
   flask --app app run --debug
   ```

4. Open <http://127.0.0.1:5000> in your browser.

The Flask application lives in `app.py`, page templates live in `templates/`,
and local assets live in `static/`.

## Build the GitHub Pages site

Generate the same static artifact that is published in production:

```bash
python build_static.py --output dist --base-path /haven
```

Run the complete automated test suite before committing a release:

```bash
python -m unittest discover -s tests -v
```

Pushing to `main` runs `.github/workflows/pages.yml`. The workflow installs the
Python dependencies, runs every test, builds `dist/`, and deploys only that
generated directory to GitHub Pages. A failed test or build stops deployment.

## Verify a release

After the GitHub Pages workflow succeeds:

1. Open <https://cerotona.github.io/haven/> and check Home, About, Contact,
   Donate, and Privacy on both desktop and mobile widths.
2. Confirm navigation and local CSS/JavaScript load beneath `/haven/`.
3. Confirm Contact still posts to Formspree and send one approved test inquiry.
   Verify that the inquiry arrives in the HAVEN inbox.
4. Confirm Launch List opens the Brevo signup form and use one approved test
   address. Verify that the address appears in the intended Brevo list.
5. Confirm Donate opens the official HAVEN GoFundMe without making a donation.

Form submissions use real third-party services. Use an address authorized for
testing and remove the test contact afterward if it should not remain stored.

## Roll back

The preserved pre-launch baseline is commit `93b9728`. Inspect it without
changing `main`:

```bash
git switch --detach 93b9728
```

To undo one published change while preserving history:

```bash
git switch main
git pull --ff-only
git revert <commit-to-undo>
git push origin main
```

To restore the entire pre-launch site while keeping every commit recoverable:

```bash
git switch main
git pull --ff-only
git revert --no-commit 93b9728..HEAD
git commit -m "revert: restore pre-launch HAVEN site"
git push origin main
```

Each push to `main` creates a new deployment, so the same process can also
restore a later version by reverting the rollback commit.

## Donations

The **Donate on GoFundMe** button at `/donate` uses the HAVEN fundraiser link
in `app.py` by default. Set `HAVEN_DONATE_URL` in the hosting environment
to override it with another GoFundMe link, or set it to an empty string to
hide the button. Restart the app after changing the setting.
