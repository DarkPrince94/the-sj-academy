# Change report, header logo (15 Dec 2026, second round)
Status: Implemented (reported). Tested (reported, automated, by the build author). Independently verified: NO. Accepted: NO.
Assumption: the instruction did not name the variant; the tagline-free header lockup was implemented. Owner to confirm.
- Header logo: tagline-free lockup, same artwork, cropped. New files `logo-header-light.png` / `logo-header-dark.png` (dist/assets/img); full logos unchanged and still used in footer, root page, social image, structured data. `build.py`: header-variant generation (finds the tagline band, asserts it), `layout()` header uses them; `HEADER_LOGO=full` switches back.
- `src/css/style.css`: header logo size, larger footer logo (tagline now at least 7 px cap height), compact mobile header controls (the larger lockup had made the 390 px header overflow by 8 px English / 73 px Urdu; caught by the new test, fixed before release).
- `qa.py`: new checks for logo transparency (no baked background), white lettering on dark, accessible name of the logo link (both themes and languages), header size and fit, footer tagline size, and a site-wide element-level overflow check (the earlier page-level check could not see clipped overflow). 68 checks, all pass. `QA-REPORT.md` and `qa-evidence/` (header and footer logo screenshots) regenerated.
- All 12 pages changed: header logo image path. Master log v1.3 section 15 added. README and CODE-MAP updated.
- Not changed: copy, SEO text, colours, page order, contact details.

---
# Change report, 15 Dec 2026
- Founder photo: new upload is `src/assets/img/founder.jpeg` and appears on `/en/about/` and `/ur/about/` (dist copy resized, visually matched to the upload by QA). Old file is not in the package. No references to `founder.jpg` or a logo placeholder remain. Alt text names M. Bilal. Shown 3:4 (no crop on mobile, desktop and tablet).
- Build made self-contained: `build.py` (paths only relative to the package; no /tmp, /home, /mnt); all inputs under `src/`; `requirements.txt`; README, CODE-MAP.
- Logo: link accessible name fixed in both themes (`build.py`, `layout()`/root page); footer logo enlarged (`style.css`). Header tagline is still too small to read (decision for owner).
- Fixed in `style.css`: photos stretched by HTML height attributes (`.ph img{height:auto}`); Urdu programme strip blank in RTL (`mqr` keyframes); Urdu body text larger; Urdu H1 size; gap under page titles.
- Master log updated to v1.3 (`src/content/...v1.3.md`, section 14).
- Added `qa.py`, `QA-REPORT.md`, `qa-evidence/`.


## GitHub Pages compatibility — 15 Dec 2026
- Added configurable `BASE_PATH` support to generated page links, assets, CSS font URLs, language switching, root redirect and 404 links. Empty `BASE_PATH` preserves root-host behaviour.
- Added `.github/workflows/pages.yml` to build the source package and deploy `dist/` using GitHub Actions at `/the-sj-academy/`.
- Canonical URLs, hreflang, structured data and sitemap use the configured `SITE` origin.
- This change has been prepared and locally checked; GitHub Actions deployment and live-site verification remain outstanding.


Owner confirmation — 15 Dec 2026: tagline-free header lockup is the approved variant; full logo remains in footer and elsewhere. No final site acceptance implied.


---
# Change report — Gulzar Urdu font preview (16 Dec 2026)
Status: Implemented on preview branch. Automated QA: pending. Independent visual verification: pending. Owner acceptance: pending. Not merged or deployed.
- Added the original Gulzar-Regular.ttf to src/assets/fonts and included the official SIL Open Font License 1.1 notice alongside it.
- Updated src/css/style.css so Gulzar is the first-choice typeface for Urdu body text, headings, navigation and the Urdu programme strip. AA Sameer Qamri remains the fallback.
- Updated build.py to copy the font into dist/assets/fonts and preload it on Urdu pages only.
- English font rules, font sizes, content, colours, layout rules and mobile breakpoints were not intentionally changed.


## Gulzar preview — QA result (16 Dec 2026)
- GitHub Actions quality-check run #28 (ID 49630290581): build passed; responsive/content QA 74 passed, 0 failed.
- QA report and screenshots uploaded as artifact sj-academy-qa-evidence (ID 16922970934).
- Owner visual review remains pending. Not merged, deployed or accepted.


## Gulzar typography refinement — 16 Dec 2026
- Adjusted Urdu-only font sizes and line heights to improve Gulzar readability, reduce oversized headings, and prevent clipping/overlap in tall glyphs, numbered steps and the programme strip.
- Increased small Urdu navigation, labels, location and footer text.
- No page layout, content, colour, image, English type or responsive breakpoint changes.
- Automated QA and new screenshots pending; not merged or deployed.
