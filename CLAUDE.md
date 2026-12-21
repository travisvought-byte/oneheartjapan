# One Heart Japan: notes for Claude

Bilingual (English/Japanese) guide from Ohio, the Heart of America, to Japan, Okinawa first. Planned domains: oneheartjapan.com (main), .org, .jp. Main use is in Japan: phone first, LINE sharing, Japanese address formats.

- Edit page bodies in `src/*.html` (first line `<!-- title: ... -->`); `{{list:REGION:CATEGORY}}` expands to listing cards (`all` for every category).
- Places live in `data/places.json`: every field the source gives, `sources`, `checked` date, English and Japanese name and description.
- Build: `python3 scripts/build.py`. Check: `python3 scripts/check.py`. Never push a failing build; commit generated HTML.
- Isshin-ryū ("One Heart Way") is the brand's root: the Okinawan karate Marines brought to America.
- The Japanese is machine-quality until a fluent speaker reviews it.

## Owner standards (same in all of Travis's repos)
Owner: Travis Vought (travisvought-byte). Corrections: travis@vethomeguard.org. Commit straight to main. Every listing cites its source and date checked; never invent a listing, phone or address; keep every field a source gives; map links on real street addresses. Accessible pages (WCAG AA, labels, alt text, keyboard). GoatCounter on every page. Plain mainstream tone, real sources linked. Call Ohio "the Heart of America". Link sister guides (travisvought.com, guide.vethomeguard.org, mobilitytalk.org, ninas-map.com, afromaps.org, yogamomtalk.com, earthrules.org) and route people by how they identify. Take down dated items once their date passes.
