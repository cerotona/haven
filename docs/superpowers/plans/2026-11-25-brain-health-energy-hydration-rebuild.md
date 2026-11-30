# HAVEN Brain Health, Natural Energy, and Hydration Rebuild Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Rebuild HAVEN's homepage around Brain Health, Natural Energy, and Hydration, and add a linked About Me page.

**Architecture:** Preserve the existing Flask/plain HTML/CSS/JavaScript stack. Save the current homepage as a timestamped backup, replace the homepage with a focused responsive presentation, and add a second Flask template served at `/about`.

**Tech Stack:** Flask, Jinja templates, inline CSS, vanilla JavaScript, pytest.

**Spec:** `docs/superpowers/specs/2026-11-25-brain-health-energy-hydration-rebuild-design.md`

## Global Constraints

- The formula story is juice concentrate for fruit-derived vitamins and minerals, green tea extract for natural energy/caffeine, and coconut water for electrolytes/hydration.
- Brain-health language describes HAVEN's mission and nutritional intent, not treatment, prevention, or guaranteed cognitive performance.
- Keep Guava, Mango, and Dragon Fruit.
- Keep the page responsive, accessible, and honest that the product is still in development.
- Do not invent founder identity details, testimonials, customer counts, or launch dates.

## Review Focus

- Route behavior: `/` and `/about` must both return successful HTML responses.
- Positioning consistency: old “tea-powered fruit energy” language must not remain as the dominant message.
- Formula accuracy: every ingredient role must match the user's updated recipe.
- Responsive presentation: mobile and desktop layouts must preserve readable type and usable controls.
- Reversibility: the original homepage must remain intact in a timestamped backup.

### Task 1: Protect the existing page and add route coverage

**Files:**
- Create: `templates/index.original-2026-11-25.html`
- Create: `tests/test_app.py`
- Modify: `app.py`

- [ ] **Step 1: Write the failing tests** for `/about` returning 200 and both routes containing the new positioning/formula phrases.
- [ ] **Step 2: Run `pytest -q` and verify the new `/about`/copy assertions fail for the current app.**
- [ ] **Step 3: Copy the current `templates/index.html` to the timestamped backup and add an `about()` Flask route rendering `about.html`.
- [ ] **Step 4: Run the route test and confirm the route behavior is green while homepage copy tests remain red until Task 2.**

### Task 2: Rebuild the homepage narrative and visual hierarchy

**Files:**
- Modify: `templates/index.html`

- [ ] **Step 1: Replace the hero and section copy so the first screen presents Brain Health, Natural Energy, and Hydration as the three product pillars.
- [ ] **Step 2: Rewrite the ingredient/formula, flavor, story, transparency, FAQ, metadata, and calls-to-action copy to match the updated recipe and development status.
- [ ] **Step 3: Preserve or rework the existing responsive visual system and interactions so navigation, FAQ, modals, focus states, and mobile controls remain usable.
- [ ] **Step 4: Run `pytest -q` and confirm all copy and route assertions pass.

### Task 3: Add the About Me page

**Files:**
- Create: `templates/about.html`
- Modify: `templates/index.html`

- [ ] **Step 1: Add a responsive About Me template with the HAVEN visual language, founder-mission framing, editable founder placeholder, formula philosophy, and navigation back to the homepage.
- [ ] **Step 2: Add the About link to the homepage navigation/footer and ensure the page does not invent personal biography details.
- [ ] **Step 3: Run `pytest -q` and verify `/about` includes the mission, formula roles, and placeholder language.

### Task 4: Browser verification and handoff

**Files:**
- No new source files.

- [ ] **Step 1: Check the local Flask preview at `http://127.0.0.1:5050/` and `/about`.
- [ ] **Step 2: Inspect desktop and mobile layouts, navigation, FAQ accordion, launch-list modal, and About link in the browser.
- [ ] **Step 3: Review the final diff and report the backup path plus any remaining limitation, especially that the launch-list form is still presentation-only.
