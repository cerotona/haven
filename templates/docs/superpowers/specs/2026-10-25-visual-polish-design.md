# Haven visual polish design

## Intent

Refine the existing single-page Haven launch site so it feels more deliberate and premium while preserving its neon tropical identity, content, CSS-rendered product cans, and overall section structure.

## Goals

- Improve hierarchy around the hero, product cans, flavor cards, and calls to action.
- Reduce visual noise from competing glows and overly strong effects.
- Improve spacing, typography rhythm, borders, shadows, and interactive states.
- Make the navigation, modals, FAQ rows, and footer feel like part of one coherent system.
- Strengthen narrow-screen layout behavior without changing the site’s information architecture.

## Non-goals

- No new product imagery or external dependencies.
- No copy, claims, signup behavior, or content restructuring changes.
- No backend, analytics, SEO, or accessibility remediation in this pass.

## Approach

Use the existing CSS and HTML with a targeted refinement pass. Preserve the current palette and animated can illustrations, but establish clearer surface treatments, calmer background effects, more consistent control sizing, stronger hover/focus/active states, and more intentional responsive spacing. This is preferred over a full art-direction change because it delivers visible polish with minimal layout and brand risk.

## Implementation calls

- Keep the dark base and pink/orange/lime accent palette.
- Use lower-opacity glows and more restrained shadows for depth.
- Treat buttons, cards, modals, FAQ rows, and navigation as one shared component language.
- Make the hero product group the primary visual focal point.
- Use CSS-only changes wherever possible and keep the file self-contained.

## Acceptance checks

- Desktop and mobile layouts retain all existing sections and controls.
- Hero and flavor cards have clearer visual hierarchy at 320px, 480px, 768px, and desktop widths.
- Buttons and interactive surfaces have visible hover, active, and keyboard-focus states.
- No JavaScript syntax errors or broken IDs are introduced.
- Reduced-motion behavior remains respected.
