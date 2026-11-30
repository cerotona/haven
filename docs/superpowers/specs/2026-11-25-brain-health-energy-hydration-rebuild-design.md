# HAVEN Brain Health, Natural Energy, and Hydration Rebuild

## Intent

Rebuild the HAVEN landing experience so visitors immediately understand the product as a juice-concentrate beverage designed around three connected goals: natural vitamins and minerals that support the brand's brain-health mission, natural energy from green tea extract, and hydration/electrolytes from coconut water.

The existing dark tropical visual identity, flavor concept, and reversible local workflow remain useful, but the current copy overemphasizes energy and describes the formula inconsistently.

## Goals

- Make Brain Health, Natural Energy, and Hydration the primary narrative pillars.
- Correct the formula story: juice concentrate for fruit-derived vitamins and minerals, green tea extract for natural caffeine/energy, and coconut water for electrolytes/hydration.
- Keep claims responsible: describe the mission and nutritional role without promising to prevent, treat, or cure disease.
- Preserve the three-flavor concept: Guava, Mango, and Dragon Fruit.
- Add a distinct About Me page explaining the founder's motivation without inventing personal biography details.
- Keep the current page recoverable through an untouched backup copy before edits.
- Preserve responsive behavior, accessible navigation, FAQ interactions, and the launch-list flow.

## Non-goals

- No medical claims or clinical proof claims.
- No new email provider, database, or purchase flow in this rebuild.
- No invented founder name, credentials, testimonials, customer counts, or launch date.
- No need to discard the existing visual language unless it conflicts with the new hierarchy.

## Anti-goals

- Do not present HAVEN as a treatment or guaranteed cognitive-performance product.
- Do not imply that vitamins, minerals, caffeine, or electrolytes replace a balanced diet, sleep, or medical care.
- Do not hide that the product is still in development.

## Approaches considered

1. Preserve the existing page and rewrite its copy. Lowest risk, but the three pillars would remain secondary to the existing energy-drink structure.
2. Recommended: rebuild the homepage hierarchy around the three pillars while preserving the existing tropical visual system, flavor visuals, interactions, and reversible local files. This gives the new positioning a clear first impression without throwing away useful work.
3. Replace the page with a minimal brand site and move all formula detail to separate pages. Cleaner, but weaker for explaining the product to first-time visitors and unnecessary for the current scope.

## Chosen experience

- Hero: “Brain-ready days start with the basics” style positioning, with a clear subtitle naming the three benefits and a primary action to explore the formula.
- Three-pillar section: Brain Health, Natural Energy, Hydration, each tied to the supplied ingredient story.
- Formula section: juice concentrate, green tea extract, and coconut water explained plainly, with a development-status note.
- Flavors section: retain Guava, Mango, and Dragon Fruit while making flavor descriptions consistent with the concentrate-based formula.
- Mission/About preview: link to a separate `about.html` page.
- FAQ and launch list: rewrite around the new formula and careful development-stage language.
- About Me page: founder/motivation page using only information supplied by the user; leave a clearly editable founder placeholder rather than fabricating identity details.

## Implementation calls

- Use the existing Flask app and plain HTML/CSS/JavaScript; add an `about.html` template and an `/about` route.
- Create a timestamped backup of the current `templates/index.html` before changing it.
- Keep the design self-contained unless a small shared stylesheet extraction materially reduces duplication.
- Add automated checks for route availability and required positioning/formula text, then run a local browser smoke test and inspect responsive behavior.

## Open content decision

The user has not supplied a founder name, personal history, or preferred first-person story. The About Me page will therefore use an honest founder-mission structure with a placeholder that can be replaced later, rather than inventing those details.
