# HAVEN GitHub Pages Launch Design

## Intent

Publish HAVEN as a trustworthy prelaunch website at a public GitHub Pages URL while preserving the existing visual design and the founder’s brain-health mission. The public site must clearly describe a beverage still in development, collect contact and launch-list information transparently, and provide a versioned rollback path.

## Goals

- Create a public `cerotona/haven` GitHub repository and deploy it with GitHub Pages.
- Preserve the current homepage, About, Contact, and Donate experiences on desktop and mobile.
- Add a HAVEN privacy policy and conspicuous links beside data-collection forms and in site footers.
- Keep Formspree for contact messages, Brevo for launch-list subscriptions, and GoFundMe for donations.
- Tighten beverage language so the site presents brain health as HAVEN’s mission without claiming that the unfinished drink improves cognition or treats disease.
- Make donation wording consistently describe product development unless a specific charitable allocation is later established.
- Verify the static build, internal links, public external links, mobile navigation, and browser console before launch.

## Non-goals

- Selling beverages or accepting payments directly on the HAVEN website.
- Claiming final nutrient, electrolyte, caffeine, recovery, or cognitive benefits before the formula is verified.
- Adding analytics, advertising trackers, user accounts, or a database.
- Replacing Formspree, Brevo, or GoFundMe.

## Constraints

- GitHub Pages serves static files, so Flask remains a local authoring and test tool rather than the production server.
- The repository will be public and named `haven` under the connected `cerotona` GitHub account.
- The deployed site must work from the `/haven/` project path and remain adaptable to a future custom domain.
- Existing visual branding, serious tone, and no-decorative-emoji preference remain unchanged.
- The original homepage backup and a Git baseline commit must be preserved for rollback.

## Approaches

### Selected: GitHub Pages static export

Render the Flask routes into a `dist/` directory, verify project-relative links, and deploy that artifact through GitHub Actions. This is the simplest and lowest-maintenance fit because all form and donation actions already use hosted services.

### Considered: GitHub repository with Render hosting

Keep Flask running behind a production WSGI server connected to GitHub. This would preserve dynamic routing but adds runtime configuration and hosting maintenance without providing a current product benefit.

### Considered: Hand-maintained duplicate static pages

Copy the rendered pages into a separate static tree. This avoids a build step but creates two sources of truth and makes future edits easy to miss, so it is rejected.

## Public Content Changes

- Reframe the homepage title and hero around a tropical drink in development rather than a direct mental-performance promise.
- Rename the first pillar to make “brain health” a mission, not an efficacy statement.
- Change high-visibility present-tense product statements to development-stage language.
- Describe the post-workout use case as an intended beverage occasion and ingredient plan until final electrolyte quantities are known.
- Keep the caffeine target clearly labeled as a target and retain the verified FDA comparison with clear serving sizes.
- Remove the untested digestion and caffeine-crash comparison from the FAQ.
- Replace standalone “Natural vitamins” footer language with factual ingredient-source language.
- Align the GoFundMe summary with recipe development, samples/testing, and production preparation. Any future research contribution remains a long-term goal unless a recipient and allocation are defined.

## Privacy Design

Create a `/privacy/` page dated November 30, 2026 that explains:

- Contact form data: name, email address, and message.
- Launch-list data: email address.
- Purposes: replying to inquiries and sending requested HAVEN development/launch updates.
- Service providers: Formspree and Brevo, with links to their privacy information.
- The site does not sell personal information or enroll contact-form senders into marketing.
- Data is retained only as long as reasonably needed for those purposes or legal/operational requirements.
- Visitors may request access, correction, or deletion through the HAVEN contact form.
- The site currently uses no HAVEN analytics or advertising trackers; third-party hosted resources and destination services follow their own policies.

Link the policy from every footer, beside the Contact form, and from the Brevo signup form once the public Pages URL exists.

## Build and Deployment

- Initialize Git and commit the current audited site as the rollback baseline before launch edits.
- Add a deterministic static exporter that renders `/`, `/about`, `/contact`, `/donate`, and `/privacy` into `dist/` with GitHub Pages-safe URLs and copied static assets.
- Add automated checks for all routes, privacy links, static outputs, project-path links, and absence of preview-only or unsupported health-claim copy.
- Add a GitHub Actions Pages workflow that runs tests, builds `dist/`, uploads the artifact, and deploys from `main`.
- Update the README with local preview, static build, deployment, live-form verification, and rollback instructions.
- Create and push the public `cerotona/haven` repository, enable Pages through Actions, and verify the resulting public URL.

## External-Service Finalization

- Update the Brevo form with the deployed privacy-policy link. Saving the public form change requires action-time confirmation.
- Prepare aligned GoFundMe summary text and update it only after action-time confirmation.
- Perform non-submitting endpoint checks automatically.
- Use one user-approved test email for final Brevo and Formspree submissions; do not invent or reuse a personal address without approval.

## Acceptance Criteria

- The public GitHub Pages URL loads all five pages without broken styles, scripts, internal links, or horizontal mobile overflow.
- Contact, Launch List, and Donate links point to the verified Formspree, Brevo, and GoFundMe destinations.
- Privacy links are visible at each collection point and in every footer.
- Brain health is presented as the founder’s mission, with no claim that HAVEN prevents dementia or improves cognition.
- Donation language consistently describes how current funds will be used.
- Automated tests and static-build checks pass, browser console checks show no errors, and Git history contains a recoverable baseline.
