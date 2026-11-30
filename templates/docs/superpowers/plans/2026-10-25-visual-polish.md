# Haven Visual Polish Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Refine Haven’s existing single-page visual system without changing its content, layout structure, or signup behavior.

**Architecture:** Keep the self-contained `index.html` architecture. Apply a targeted CSS pass to shared surfaces, typography, controls, cards, modals, FAQ rows, and responsive breakpoints, with only minimal HTML changes if a visual state needs an existing hook.

**Tech Stack:** HTML, embedded CSS, embedded vanilla JavaScript.

**Spec:** `docs/superpowers/specs/2026-10-25-visual-polish-design.md`

## Global Constraints

- Preserve the dark base and pink/orange/lime accent palette.
- Preserve all existing sections, copy, CSS-rendered cans, and controls.
- Do not add dependencies or new external assets.
- Keep the file self-contained.
- Preserve reduced-motion behavior.

## Review Focus

- Desktop hierarchy: hero product group remains the primary visual focal point.
- Narrow widths: buttons, cards, modals, and footer remain usable at 320px.
- Interactive states: hover, active, and keyboard focus are visibly distinct.
- Visual restraint: glows and shadows add depth without overwhelming text.
- Regression safety: existing IDs, JavaScript hooks, and anchor targets remain intact.

### Task 1: Refine shared visual tokens and surfaces

**Files:**
- Modify: `index.html` embedded CSS near `:root` and shared component rules.

- [ ] Adjust the color, border, shadow, radius, and spacing tokens to create a calmer layered surface system.
- [ ] Refine navigation, buttons, section headings, gradient lines, cards, and footer surfaces to use the shared system consistently.
- [ ] Add clear `:focus-visible`, `:active`, and disabled-safe visual states without changing behavior.
- [ ] Check that all existing selectors and JavaScript hooks remain unchanged.

### Task 2: Refine hero, product cans, and flavor cards

**Files:**
- Modify: `index.html` hero, can, flavor-card, and related responsive CSS.

- [ ] Improve hero spacing and type scale so the headline, subtitle, CTAs, and product group read in a deliberate order.
- [ ] Reduce competing background glow intensity and strengthen the product group’s depth with restrained shadows and highlights.
- [ ] Improve flavor-card padding, visual balance, tag treatment, and hover behavior while preserving all three existing cards.
- [ ] Tune desktop, tablet, and mobile dimensions for the hero cans and large flavor cans.

### Task 3: Refine modal, FAQ, CTA, and footer presentation

**Files:**
- Modify: `index.html` modal, FAQ, final CTA, footer, and responsive CSS.

- [ ] Make modal surfaces, close controls, inputs, and submit controls visually consistent with the rest of the page.
- [ ] Improve FAQ row spacing, divider treatment, expanded-state contrast, and toggle motion without changing the accordion logic.
- [ ] Refine final CTA and footer spacing so the page ends with a clear conversion moment.
- [ ] Ensure the mobile menu and modals remain visually usable at narrow widths.

### Task 4: Verify the visual refinement

**Files:**
- Test: `index.html` and the design/plan documents.

- [ ] Run JavaScript syntax validation by extracting the inline script and compiling it with Node.
- [ ] Check that all referenced IDs still exist and that anchor targets remain present.
- [ ] Check CSS media-query coverage and inspect the changed rules for accidental overflow or hidden content.
- [ ] Review the final diff and report any limitations of non-browser verification.
