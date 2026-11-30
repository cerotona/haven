# Haven

A Flask-powered landing page for Haven.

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

The Flask application lives in `app.py`, while page templates belong in the
`templates/` directory. Add CSS, JavaScript, and image files to a `static/`
directory as the site grows.

## Donations

The **Donate on GoFundMe** button at `/donate` uses the HAVEN fundraiser link
in `app.py` by default. Set `HAVEN_DONATE_URL` in the hosting environment
to override it with another GoFundMe link, or set it to an empty string to
hide the button. Restart the app after changing the setting.
