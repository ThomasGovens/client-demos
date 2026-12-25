# THE ONE PROMPT — paste everything below into Antigravity (client-demos repo open)

You are the lead agent. Swarm this build: spawn parallel sub-agents for (1) design/layout, (2) copy/SEO, (3) motion/scrollytelling, (4) QA/accessibility/performance, then integrate their work yourself into ONE finished file. Do not stop at a first draft — iterate until every acceptance criterion below passes, then report.

## Mission
Build `glory-glassforge/index.html` — a single-page, phone-first, fancy/bougie scrollytelling booking-resume site for Michael Alexander Kaldis: glassblower + fire performer, creator of Parafuego. Thomas promised him this demo TODAY (Dec 25, 2026) as a gift. It must feel like a gift, not a template.

## Read first (in this order)
1. `glory-glassforge/HANDOFF.md` — full spec, verified facts, guardrails, SEO filenames + alt-text table, and the Dec 25 update section (brand hierarchy, teaching, no phone, Mark stub). The update section supersedes anything earlier it contradicts.
2. `glory-glassforge/assets/` — 32 SEO-named files. Use ONLY these. No stock, no AI imagery, no external images.

## Non-negotiables
- Brand: HIS NAME leads. Michael Alexander Kaldis primary; The Glory Glassforge = glasswork subsection; Parafuego = fire subsection.
- Verified facts only. Invent NOTHING: no prices, dates, testimonials, awards, years of experience, insurance, act length, travel radius, email, or phone number. He explicitly does not want his personal phone on the site.
- Parafuego wording: "only a handful of people on Earth can perform" — never an exact count. He performs AND teaches it, travels anywhere in the US. Glass demos bookable too.
- Glass venues: Sherwood Forest Faire + New York Renaissance Faire. Do not claim Texas for glass.
- Mark Haller: one factual lineage line ("Trained under master glassblower Mark Haller") + a designed section stub awaiting Mikey's own words/photos. Do not write a tribute for him.
- Booking CTA links to https://facebook.com/Mikey.Alex — no fake form.
- Exact disclaimer visible: "Concept sample, not a client site. Preview prepared by Thomas Govens."
- noindex/nofollow, canonical, OG tags (hero image), meta description, Person schema with verified facts only.
- Keep photographer watermarks visible; small photo-credit line in footer.
- Alt text from the HANDOFF table for every image; aria-labels on videos/CTAs.

## Design bar (this is where you earn it)
Dark forge world: charcoal/black, furnace orange/amber, glass teal/blue accents. Big display typography. Scrollytelling, not a brochure:
- Pinned/sticky hero reveal: Parafuego fire-arc photo (michael-kaldis-parafuego-fire-arc.jpg) with name/title animating in on scroll.
- A fire-arc line motif that draws itself across section transitions.
- Ember particles + subtle parallax in hero/Parafuego sections.
- Parafuego section with stage video (parafuego-stage-fire-show.mp4, poster, muted, playsinline, preload="metadata", click or in-view play — never autoplay with sound).
- Glass section: torch photos, booth, sign portrait; Sherwood/New York resume strip.
- Gallery moment: the 16 gallery pieces, lazy-loaded, tap-to-enlarge lightbox if clean; horizontal-scroll or masonry feel, not a plain grid.
- Book Me: three cards — Live Glass Blowing Demos / Parafuego Performance / Learn Parafuego (teaching). "Available for events across the US — fly-out gigs welcome."
- Sticky mini Book bar appears after hero; CTA reachable in one tap at all times.
- Bougie but usable: readable text over imagery, no scroll-jacking, no trapped scrolling, tap targets ≥44px.
- prefers-reduced-motion: clean static version, all content visible, no essential info hidden behind animation.
- Animations via IntersectionObserver/CSS with graceful fallback if JS fails — content must never be invisible without JS.

## Swarm workflow
1. Design agent: layout system, type scale, palette, section choreography. Must look distinct from every other demo in this repo — check 2 existing demos and deliberately differ.
2. Copy/SEO agent: all copy in Mikey's voice (reflective, warm, not salesy), title/meta/OG/schema, alt text applied.
3. Motion agent: scrollytelling implementation, reduced-motion fallback, video behavior.
4. QA agent: runs the acceptance checklist below, screenshots at 390px and desktop, reports failures to lead.
5. Lead integrates, fixes QA failures, re-runs checklist until clean.

## Acceptance checklist (all must pass before you report)
- [ ] Single self-contained index.html; relative asset paths; zero JS console errors
- [ ] 390px mobile: no horizontal scroll, hero readable, sticky Book bar works, gallery usable one-handed
- [ ] Desktop: layout intentional, not stretched mobile
- [ ] Every image has alt text; every video has poster + aria-label; lazy-loading on gallery
- [ ] Disclaimer exact text visible; noindex present; title/meta/OG/schema present and factual
- [ ] No invented facts anywhere (re-read your copy against HANDOFF verified facts)
- [ ] No phone number, no fake form, CTA opens Messenger link
- [ ] Reduced-motion version checked; no-JS version shows all content
- [ ] Page weight sane for phone (videos preload metadata only)
- [ ] Buttons/links all actually work (click-test every one)

## Boundaries
Do NOT commit, push, deploy, or contact anyone. Thomas/Aether verify and deploy. When done, report: files changed, design choices in 5 bullets, checklist results, and how to preview locally.
