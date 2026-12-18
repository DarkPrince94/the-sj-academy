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
# Gulzar Urdu typography release — 18 Dec 2026
- PR #10 merged to `main` (squash merge commit `6de34becaa5eefcf81a199d18513a6640d84ec1ba5ff425c864586cd8bc17940`).
- Adopted Gulzar and refined Urdu type hierarchy, body sizing, weight and spacing; retained the existing fallback.
- Included reviewed Urdu menu and pill spacing refinements.
- Admissions third-panel QA callout now has a dedicated `admissions-cta` class. Urdu `h2` and `p.big` are reduced only there; `p.lead` remains unchanged.
- GitHub Actions quality checks passed (PR run #60).
- GitHub Pages deployment run #9 started after merge; live completion and post-deployment verification were pending at the time of this entry.


---

# Homepage closing callout typography — 18 Dec 2026
- Added a dedicated `home-cta` class to the Home page closing callout.
- Mirrored the Admissions Urdu sizing for `h2` and `p.big` on desktop and mobile; the middle `p.lead` remains unchanged.
- The rule is scoped only to the Home page closing callout; Admissions and other sections remain unaffected.
- PR #11 merged into `main` by squash on 18 Dec 2026 (merge commit `c98f7d607305d8d7a66ee0538f9c6d173d2683440d90d95912c59f9e4d37c068`).
- Pre-merge quality checks passed (run #64); post-merge quality checks also passed (run #65), including bilingual build and responsive/content QA.
- GitHub Pages deployment workflow run #12 completed successfully; both build and deploy jobs passed.
- Owner reviewed and approved the local preview. Independent visual inspection of the public live page is not claimed.
- PR #11 is merged and closed; no open pull requests remain. Release and documentation closeout: **complete**.
