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
# Final release closeout — 15 Dec 2026

- PR #2 merged: https://github.com/DarkPrince94/the-sj-academy/pull/2 (merge commit `858834d2cc2df8bb877bb940612b22dfd30ad834046b4f2af616f04341862df1`). The sticky-header backdrop-filter issue was removed; the mobile panel receives explicit viewport sizing and scrolling; Playwright now asserts actual desktop/mobile/tablet menu visibility.
- Final QA workflow run #10: 72 passed, 0 failed. Evidence artifact: `sj-academy-qa-evidence`, ID `16903380924`. https://github.com/DarkPrince94/the-sj-academy/actions/runs/49587217666
- Deployment workflow run #5 succeeded and published the merge commit to GitHub Pages: https://github.com/DarkPrince94/the-sj-academy/actions/runs/49587217528
- Live website: https://darkprince94.github.io/the-sj-academy/
- Owner checked the live menu and confirmed it works; owner then declared the website complete.
- Project status: **complete and accepted**.
- At the time of this 15 December closeout entry, the enquiry form was inactive. PR #4 later replaced it with a WhatsApp hand-off; see the Contact release corrections entry below. Safari/Firefox, screen-reader and Lighthouse/Core Web Vitals testing were not performed; external service hand-off and live map rendering were not independently exercised; Google Business Profile work remains deferred.


---
# Contact release corrections — 15 Dec 2026
Status: Implemented, merged and deployed. QA workflow run #26: 74 passed, 0 failed. Deployment workflow run #6 succeeded.
- PR #4: https://github.com/DarkPrince94/the-sj-academy/pull/4; merge commit `dbb1c6cfc3eaf316442b1fe7aa8df1520898a45a5365196034458cbef5fa3bdc`.
- English and Urdu Contact forms now validate all four required fields and open WhatsApp with a prefilled enquiry addressed to `+92 312 283 3429`; the visitor reviews and presses Send.
- The website does not transmit or store submissions; no backend, paid service or WhatsApp Business API is used. Actual WhatsApp delivery remains dependent on the visitor's device and action.
- Added `thesjacademy@gmail.com` to both Contact pages and the footer, with mailto links; added the email icon/contact row and structured-data email.
- Corrected Urdu email ordering/direction, exact phone-number handling, form validation, message encoding and WhatsApp navigation.
- QA artifact: `sj-academy-qa-evidence`, ID `16921940397`; [QA run #26](https://github.com/DarkPrince94/the-sj-academy/actions/runs/49626483547). [Deployment run #6](https://github.com/DarkPrince94/the-sj-academy/actions/runs/49626483522).
- Owner manually confirmed the email is visible and working on the live English and Urdu pages.
