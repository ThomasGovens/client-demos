# Gemini handoff — Mikey / The Glory Glassforge demo (Dec 25, 2026)
Thomas promised Mikey a demo by end of day Dec 25, 2026 as a gift. Build ONE self-contained index.html demo page. Aether verifies/deploys to ThomasGovens/client-demos GitHub Pages. Do not contact Mikey or any business. No outreach, no spending, no DNS.

## Assets
Drive folder "Mikey - Glory Glassforge Assets": https://drive.google.com/drive/folders/1i4IvxM9O_of_HsMAO-eiRhMlkYo05Vso
- mikey-assets-images.zip (70 images, mikey-001..074 with gaps where videos sit)
- mikey-assets-videos.zip (6 videos: 016, 017, 018, 019, 075, 076)
All assets are Mikey's own, sent by him for this site. Use ONLY these photos/videos. No stock, no AI imagery. Keep photographer watermarks visible — do not crop them out; add a small photo-credit line ("Performance photos by MH Photography" where watermarked — confirm exact credit wording with Mikey later, keep generic if unsure).

## Verified facts only (no invented data)
- Michael Alexander Kaldis ("Mikey"), journeyman glassblower, The Glory Glassforge.
- Former apprentice of master glassblower Mark Haller (one gentle line max; Mikey has not approved story copy yet — keep it factual and brief, e.g. "Trained under master glassblower Mark Haller").
- Faires: Sherwood Forest Faire (Booth 425), New York Renaissance Faire (glassblower since 2025), Texas Renaissance Festival.
- Creator of Parafuego, a fire-bending umbrella/staff vortex technique. Approved wording: "a technique only a handful of people on Earth can perform." Do NOT claim an exact count.
- Glass work shown in photos: goblets, mugs, bowls, vases, cups, plates, sculptural pieces. No prices (none provided). No custom-order claims (unconfirmed).
- Booking: he wants event bookings / fly-out gigs for glass blowing and juggling/fire performance. Contact CTA: Facebook Messenger link https://facebook.com/Mikey.Alex (no email provided — do not invent one). No booking form that goes nowhere; CTA button links to Messenger.
- Do NOT invent: years of experience, awards, testimonials, prices, dates for 2027, insurance, act length, travel radius.

## Page structure (one page, phone-first)
Dark forge palette: charcoal/black, furnace orange/amber, glass teal/blue accents. Distinct design — not a landscaping/barber template recolor. Big typography, fire-arc motif.
Thomas direction Dec 25, 2026: "single page is fine, but remember, fancy, bougie, scrollytelling." Build it as a scroll-driven story, not a brochure: pinned/sticky hero that reveals as you scroll, sections that animate in (fire arc drawing across, ember particles, parallax on hero/gallery), a horizontal-feel gallery moment, big display type, smooth reveal choreography phone-first. Balance rule (Thomas Dec 24): fancy must not make it harder to use — Book Me CTA reachable within one tap at all times (sticky mini-bar after hero), text readable over imagery, no scroll-jacking that traps the user, prefers-reduced-motion gets a clean static version, animations via IntersectionObserver/CSS with graceful fallback, zero JS errors, page still fast on a phone.
1. Hero — #4 (Parafuego arc, full body) or #6 (umbrella + arc). Name: "Michael Alexander Kaldis" + "The Glory Glassforge". Line: "Glassblower & fire performer — creator of Parafuego." CTA: "Book Mikey" (Messenger).
2. Parafuego — what it is in 2-3 plain sentences, #14 (daytime umbrella + arc), #3 or #12. Video #18 (stage Parafuego, vertical) embedded muted/loop or click-to-play, poster frame.
3. Live glass — #9/#10 (torch work), #21 (blowpipe at booth), #38 (booth), #74 (Mikey holding Glory Glassforge sign). Sherwood/New York/Texas resume strip.
4. The work — gallery grid, best pieces: #24/#39 goblet, #27 amber bowl, #31 bowl, #41 glowing vase, #52 goblet, #57 blue plate, #61/#62 dragon mug, #63 blue set, #65 vase, #69/#70 goblets, #72 rainbow mug, #28 goblet lineup, #40 booth display. Lazy-load, tap to enlarge if easy.
5. Book me — two cards: Live Glass Blowing Demos / Parafuego & Fire Performance. "Available for events — fly-out gigs welcome." CTA Messenger. No prices.
6. Footer — concept disclaimer (below), photo credit, "Demo prepared by Thomas Govens".

## Standards
- Exact disclaimer visible: "Concept sample, not a client site. Preview prepared by Thomas Govens."
- noindex/nofollow, canonical, OG tags, Person/LocalBusiness-ish schema with only verified facts.
- Relative paths, single index.html, images referenced as local files Aether will place beside it (use filenames mikey-004.jpg etc exactly).
- Compress/resize guidance: hero ≤1600px wide, gallery ≤900px; keep total page weight sane for phone.
- Reduced-motion respected; no autoplay with sound; buttons actually work; zero JS errors (CI will click-test).
- Alt text describing each photo plainly.

## Return
One index.html + list of image files used. Aether verifies (disclaimer/noindex/links/JS/mobile), deploys to client-demos/glory-glassforge/, sends Thomas the live link for his Pixel check before Mikey sees it.

## SEO filenames + alt text (Dec 25, 2026 — supersedes mikey-### names above)
Assets in glory-glassforge/assets/ were renamed descriptive kebab-case for image SEO. Use these exact filenames and alt text (adapt lightly, keep keywords natural, no stuffing):
- michael-kaldis-parafuego-fire-arc.jpg — "Michael Kaldis performing Parafuego, sweeping a huge arc of fire with a staff and umbrella" (hero, was #4)
- parafuego-fire-umbrella-performance.jpg — "Parafuego fire umbrella performance at night" (#6)
- michael-kaldis-parafuego-umbrella.jpg — "Michael Kaldis holding a parasol while trailing a ribbon of fire" (#14)
- parafuego-fire-vortex-night.jpg (#3), parafuego-fire-bending-performance.jpg (#12), fire-umbrella-parafuego-daytime.jpg (#13), parafuego-fire-arc-faire.jpg (#15) — alt: describe Parafuego fire performance plainly.
- michael-kaldis-glassblowing-torch.jpg — "Michael Kaldis shaping a glass goblet with a torch" (#10); glassblower-torch-work-goblet.jpg (#9) similar.
- glory-glassforge-booth.jpg — "The Glory Glassforge glassblowing booth at the faire" (#38)
- michael-kaldis-glory-glassforge-sign.jpg — "Michael Kaldis holding The Glory Glassforge sign" (#74)
- michael-kaldis-renaissance-faire-parade.jpg (#8)
- Gallery: hand-blown-black-glass-goblet.jpg, amber-swirl-hand-blown-glass-bowl.jpg, hand-blown-glass-goblets-lineup.jpg, amber-hand-blown-glass-bowl.jpg, crackle-glass-goblet-glory-glassforge.jpg, glory-glassforge-glassware-display.jpg, glowing-amber-glass-vase.jpg, blue-crackle-hand-blown-goblet.jpg, cobalt-blue-hand-blown-glass-plate.jpg, dragon-handle-glass-mug.jpg, amber-dragon-glass-mug.jpg, blue-swirl-hand-blown-glass-set.jpg, pink-hand-blown-glass-vase.jpg, blue-swirl-glass-goblet.jpg, blue-black-hand-blown-goblet.jpg, rainbow-swirl-glass-mug.jpg — alt pattern: "Hand-blown [color/style] glass [piece] by Michael Kaldis, The Glory Glassforge".
- Videos: parafuego-stage-fire-show.mp4 (+poster), parafuego-arena-performance.mp4 (+poster). Video title/aria-label: "Parafuego fire performance by Michael Kaldis".
SEO basics: title "Michael Alexander Kaldis | The Glory Glassforge — Glassblower & Parafuego Fire Performer", meta description with glassblower/fire performer/booking keywords, OG image = hero, schema Person with jobTitle glassblower/fire performer (verified facts only). Demo stays noindex until it becomes his real site — SEO structure ready for launch day.

## Mikey update Dec 25, 2026 12:33–12:40 PM CT (supersedes brand/contact notes above)
- Brand hierarchy: website as HIS NAME (Michael Alexander Kaldis) primary, with subsections for glasswork (The Glory Glassforge) and fire performance (Parafuego). Hero/title lead with his name.
- Glass blowing: Sherwood Forest Faire + New York Renaissance Faire (his words). Do not list Texas as a glass venue unless he confirms; Texas connection is performance-side unless clarified.
- Booking scope expanded: available to travel within the United States to perform OR TEACH Parafuego; glassblowing demonstrations also available for contact/booking.
- Contact: unsure of best method; does NOT want personal phone number on the site. Keep Messenger CTA for demo; flag email/booking form as decision for real site. Never publish a phone number.
- Mark Haller: Mikey will write a few words about Mark himself and find photos of Mark's work. Demo keeps one factual lineage line only; leave a designed space/section stub for his words + Mark photos when they arrive. Do not write the tribute for him.
