# HAVEN GitHub Pages Launch Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Publish a versioned, privacy-aware HAVEN prelaunch site from `cerotona/haven` through GitHub Pages.

**Architecture:** Flask remains the local source renderer and test surface. A deterministic Python exporter renders each public route under the GitHub Pages `/haven/` base path into `dist/`; GitHub Actions tests, builds, and deploys that artifact. Formspree, Brevo, and GoFundMe remain external services.

**Tech Stack:** Python 3, Flask 3.1, unittest, HTML/CSS/JavaScript, Git, GitHub Actions, GitHub Pages.

**Spec:** `docs/superpowers/specs/2026-11-30-github-pages-launch-design.md`

## Global Constraints

- Preserve the existing serious HAVEN visual direction and avoid decorative emoji.
- Keep brain health as the founder’s mission without claiming the unfinished drink improves cognition or treats disease.
- Keep final nutrient, electrolyte, and caffeine amounts explicitly pending.
- Keep Formspree endpoint `https://formspree.io/f/mqpqvgpl`, the supplied Brevo form, and GoFundMe share link `https://gofund.me/af45cc892`.
- Generate GitHub Pages-safe paths from a configurable base path; default production base is `/haven`.
- Preserve the original homepage backup and create a recoverable Git baseline before launch edits.
- Do not submit forms or save public Brevo/GoFundMe edits without action-time user confirmation.

## Review Focus

- A project Pages deployment under `/haven/` must never emit internal links rooted at the account domain.
- Every page that collects or routes users to collection of personal information must expose the privacy policy before submission.
- A contact inquiry must not subscribe its sender to marketing.
- Development-stage copy must not imply verified cognitive, recovery, nutrient, or caffeine-crash outcomes.
- Static output must include every public route and all local CSS/JavaScript assets without browser console errors.

---

### Task 1: Versioned Rollback Baseline

**Files:**
- Modify: `.gitignore`
- Track: current project source, tests, design, and plan

**Interfaces:**
- Produces: Git `main` baseline commit and isolated `launch/github-pages` branch for all later tasks.

- [ ] **Step 1: Add generated and local-only paths to `.gitignore`**

Ignore `venv/`, `.venv/`, `__pycache__/`, `*.pyc`, `.DS_Store`, `dist/`, and `.superpowers/` while retaining the original homepage backup.

- [ ] **Step 2: Initialize Git and configure a repository-local GitHub noreply identity**

Run `git init -b main`, derive the authenticated GitHub login and numeric user ID with `gh api user`, and configure `user.name` plus `<id>+<login>@users.noreply.github.com` locally.

- [ ] **Step 3: Verify the current site before the baseline commit**

Run: `venv/bin/python -m unittest discover -s tests -v && venv/bin/python -m py_compile app.py && node --check static/home.js`

Expected: all current tests pass and both syntax checks exit 0.

- [ ] **Step 4: Commit the audited baseline and create the launch branch**

Commit message: `chore: preserve pre-launch HAVEN baseline`

Create and switch to `launch/github-pages`.

---

### Task 2: Privacy Page and Safer Public Copy

**Files:**
- Create: `templates/privacy.html`
- Modify: `app.py`
- Modify: `templates/index.html`
- Modify: `templates/about.html`
- Modify: `templates/contact.html`
- Modify: `templates/donate.html`
- Modify: `templates/_interior_header.html`
- Modify: `static/site.css`
- Test: `tests/test_app.py`

**Interfaces:**
- Produces: Flask endpoint `privacy`, consistent footer/privacy links, privacy disclosure at contact collection, and development-stage marketing copy consumed by Task 3.

- [ ] **Step 1: Write failing route and copy tests**

Add tests asserting `/privacy` returns 200; every public page links to `/privacy`; the Contact disclosure links to the policy and does not mention marketing enrollment; the policy names Formspree and Brevo plus access/correction/deletion choices; and unsupported phrases `Fuel your mind`, `help you rehydrate`, `natural vitamins. tea energy`, and `caffeine crashes` are absent from rendered pages.

- [ ] **Step 2: Run the focused tests and verify RED**

Run: `venv/bin/python -m unittest tests.test_app.HavenRoutesTest.test_privacy_page_explains_collection_and_choices tests.test_app.HavenRoutesTest.test_every_public_page_links_to_privacy tests.test_app.HavenRoutesTest.test_public_copy_stays_at_development_stage -v`

Expected: FAIL because the privacy route and revised copy do not exist.

- [ ] **Step 3: Implement the privacy route, page, links, and approved copy changes**

Use the exact provider/purpose/retention/choice scope in the design. Preserve the founder’s dementia story and describe brain health as the mission. Use factual ingredient-source language and intended-use wording throughout.

- [ ] **Step 4: Run focused and full tests**

Run: `venv/bin/python -m unittest discover -s tests -v`

Expected: all tests pass.

- [ ] **Step 5: Commit**

Commit message: `feat: add privacy disclosures and launch-safe copy`

---

### Task 3: Deterministic GitHub Pages Export

**Files:**
- Create: `build_static.py`
- Create: `tests/test_static_build.py`
- Modify: `app.py`
- Modify: templates containing internal links or static asset URLs
- Modify: `.gitignore`

**Interfaces:**
- Consumes: all routes and privacy links from Task 2.
- Produces: `build_site(output_dir: Path, base_path: str) -> None` and complete `dist/` artifact for Task 4.

- [ ] **Step 1: Write failing exporter integration tests**

Test an export with base path `/haven` and assert `index.html`, `about/index.html`, `contact/index.html`, `donate/index.html`, `privacy/index.html`, `static/site.css`, `static/home.js`, and `.nojekyll` exist. Parse generated HTML and assert internal links/assets use `/haven/`, external Formspree/Brevo/GoFundMe links are unchanged, and no localhost URL is emitted.

- [ ] **Step 2: Run exporter tests and verify RED**

Run: `venv/bin/python -m unittest tests.test_static_build -v`

Expected: FAIL because `build_static.py` does not exist.

- [ ] **Step 3: Implement `build_site(output_dir: Path, base_path: str) -> None`**

Render real Flask routes with the configured script root, write directory-style pages, copy only required local assets, add `.nojekyll`, and reject base paths that are not empty or a single normalized absolute path.

- [ ] **Step 4: Build and verify the artifact**

Run: `venv/bin/python -m unittest tests.test_static_build -v && venv/bin/python build_static.py --output dist --base-path /haven`

Expected: tests pass and `dist/` contains all five pages plus assets.

- [ ] **Step 5: Run the complete suite and commit**

Run: `venv/bin/python -m unittest discover -s tests -v`

Expected: all tests pass.

Commit message: `feat: export HAVEN for GitHub Pages`

---

### Task 4: Automated Pages Deployment and Release Documentation

**Files:**
- Create: `.github/workflows/pages.yml`
- Modify: `README.md`
- Test: `tests/test_static_build.py`

**Interfaces:**
- Consumes: `build_static.py` and test commands from Task 3.
- Produces: Pages deployment workflow and documented local/release/rollback process for Task 5.

- [ ] **Step 1: Add a failing release-contract test**

Assert the workflow runs the complete unittest suite, builds `dist/` with `/haven`, uploads the Pages artifact, and deploys Pages; assert README documents the live build, form verification, and Git rollback commands.

- [ ] **Step 2: Run the focused test and verify RED**

Run: `venv/bin/python -m unittest tests.test_static_build.StaticBuildTest.test_pages_release_contract -v`

Expected: FAIL because the workflow and release documentation do not exist.

- [ ] **Step 3: Implement the workflow and documentation**

Use current official GitHub Pages action versions, least-required workflow permissions, concurrency protection, Python dependency caching, test-before-build ordering, and `dist/` as the uploaded artifact.

- [ ] **Step 4: Verify locally and commit**

Run: `venv/bin/python -m unittest discover -s tests -v && venv/bin/python build_static.py --output dist --base-path /haven`

Expected: all tests pass and the build exits 0.

Commit message: `ci: deploy HAVEN with GitHub Pages`

---

### Task 5: GitHub Repository and Public Deployment

**Files:**
- No new source files unless deployment verification exposes a tested defect.

**Interfaces:**
- Consumes: green `launch/github-pages` branch and Pages workflow from Task 4.
- Produces: public `https://cerotona.github.io/haven/` deployment and remote rollback history.

- [ ] **Step 1: Review branch state and merge locally into `main`**

Verify a clean working tree, inspect the baseline-to-HEAD log/diff, fast-forward `main` to the launch branch, and rerun the full suite.

- [ ] **Step 2: Create and push the public repository**

Run `gh repo create cerotona/haven --public --source=. --remote=origin --push`, reusing the repository instead of recreating it if it already exists.

- [ ] **Step 3: Configure Pages for GitHub Actions**

Use the GitHub API/CLI to select Actions as the Pages build type if the first workflow run requires it, then push or rerun the existing deployment rather than creating duplicate repositories or workflows.

- [ ] **Step 4: Wait for the Pages workflow and verify production**

Confirm the workflow conclusion is successful. Check all five public URLs, CSS/JS asset responses, internal navigation, mobile overflow, Launch List destination, Contact form action, Donate destination, privacy links, and browser console.

- [ ] **Step 5: Record deployment verification**

Add the literal public URL and verification date to README only if the URL differs from the expected Pages URL or documentation lacks it; commit and push any resulting documentation-only change.

---

### Task 6: External-Service Alignment and End-to-End Forms

**Files:**
- No local source changes unless production verification reveals a tested mismatch.

**Interfaces:**
- Consumes: deployed `/privacy/` URL and final donation wording.
- Produces: aligned Brevo privacy disclosure, aligned GoFundMe summary, and verified Formspree/Brevo submissions.

- [ ] **Step 1: Prepare exact external edits**

Brevo disclosure: link the deployed HAVEN Privacy Policy and state that subscribers receive HAVEN development and launch updates and can unsubscribe from any email.

GoFundMe summary: state that the launch fund supports recipe development, samples and testing, and production preparation; keep future support for brain-health research clearly aspirational.

- [ ] **Step 2: Request action-time confirmation and one test email**

Immediately before saving public Brevo/GoFundMe edits or submitting forms, ask the user to confirm those actions and provide the specific email address to use for both tests.

- [ ] **Step 3: Save and verify the public external edits**

After confirmation, update Brevo and GoFundMe, then read back the public form/campaign wording without making a donation.

- [ ] **Step 4: Submit and verify one test through each form**

Submit a clearly labeled HAVEN launch test through Formspree and subscribe the approved email through Brevo. Verify the Formspree submission reaches its configured destination and the address appears in the selected Brevo list; report any provider-side confirmation or inbox limitation precisely.

- [ ] **Step 5: Run final release verification**

Run the local full suite, inspect the deployed site again, and confirm the GitHub Pages workflow remains green after any final documentation commit.
