# QA report — historical recorded run
Status: Historical automated run recorded by the build author. This report has not been regenerated after the documentation cleanup. It is not an independent audit.
Environment recorded at the time: headless Chromium 158.0.8127.107 via Playwright; the built site was served locally from dist/.
Recorded result at the time: 68 passed, 0 failed. This is not a fresh test run.

| Check | Result | Detail |
|---|---|---|
| 12 pages: lang/dir, single H1, canonical, hreflang, exact SEO title+description, required images, alt text, JSON-LD, OG, favicon, internal links | PASS | [] |
| sitemap: 12 URLs, 24 alternates | PASS |  |
| robots.txt allows crawling, references sitemap | PASS |  |
| 404 page exists (noindex) | PASS |  |
| root offers both language links (crawlable) | PASS |  |
| dist founder.jpeg matches uploaded photo (visual hash) | PASS | 0.0234375 |
| no references to old founder image/logo placeholder in dist or CSS/JS | PASS | [] |
| contrast light text ≥4.5:1 | PASS | 20.38 |
| contrast light muted ≥4.5:1 | PASS | 10.53 |
| contrast light accent text ≥4.5:1 | PASS | 5.56 |
| contrast dark text ≥4.5:1 | PASS | 20.38 |
| contrast dark muted ≥4.5:1 | PASS | 10.85 |
| contrast dark accent text (#E8743B) ≥4.5:1 | PASS | 6.79 |
| contrast white on orange CTA ≥4.5:1 | PASS | 5.56 |
| contrast light muted on card ≥4.5:1 | PASS | 9.41 |
| contrast dark muted on card ≥4.5:1 | PASS | 9.97 |
| logo-light.png: genuinely transparent (corners alpha 0, no baked light/grey/checkerboard pixels), orange present | PASS | (0, 93599) |
| logo-light.png: original black SJ lettering kept | PASS | 23311 |
| logo-dark.png: transparent corners, alpha identical to its light original (nothing added, no baked background), orange present | PASS | 93599 |
| logo-dark.png: all lettering white (no black pixels left), white lettering present | PASS | (0, 23311) |
| logo-header-light.png: genuinely transparent (corners alpha 0, no baked light/grey/checkerboard pixels), orange present | PASS | (0, 93599) |
| logo-header-light.png: original black SJ lettering kept | PASS | 20697 |
| logo-header-dark.png: transparent corners, alpha identical to its light original (nothing added, no baked background), orange present | PASS | 93599 |
| logo-header-dark.png: all lettering white (no black pixels left), white lettering present | PASS | (0, 20697) |
| header logo is the tagline-free lockup (shorter than full logo, same width) | PASS | (639, 697) |
| desktop/light: 12 pages no horizontal overflow (page-level and element-level), theme applied, no broken images | PASS | [] |
| desktop/light: no console errors / failed requests | PASS | [] |
| desktop/light: Qamri fallback font check (historical; current primary font is Gulzar) | PASS | [] |
| desktop/dark: 12 pages no horizontal overflow (page-level and element-level), theme applied, no broken images | PASS | [] |
| desktop/dark: no console errors / failed requests | PASS | [] |
| desktop/dark: Qamri fallback font check (historical; current primary font is Gulzar) | PASS | [] |
| tablet/light: 12 pages no horizontal overflow (page-level and element-level), theme applied, no broken images | PASS | [] |
| tablet/light: no console errors / failed requests | PASS | [] |
| tablet/light: Qamri fallback font check (historical; current primary font is Gulzar) | PASS | [] |
| tablet/dark: 12 pages no horizontal overflow (page-level and element-level), theme applied, no broken images | PASS | [] |
| tablet/dark: no console errors / failed requests | PASS | [] |
| tablet/dark: Qamri fallback font check (historical; current primary font is Gulzar) | PASS | [] |
| mobile/light: 12 pages no horizontal overflow (page-level and element-level), theme applied, no broken images | PASS | [] |
| mobile/light: no console errors / failed requests | PASS | [] |
| mobile/light: Qamri fallback font check (historical; current primary font is Gulzar) | PASS | [] |
| mobile/dark: 12 pages no horizontal overflow (page-level and element-level), theme applied, no broken images | PASS | [] |
| mobile/dark: no console errors / failed requests | PASS | [] |
| mobile/dark: Qamri fallback font check (historical; current primary font is Gulzar) | PASS | [] |
| logo desktop/light: header lockup file per theme, ≥44px high, link has accessible name, header fits; footer full logo tagline cap-height ≥7px (en+ur) | PASS | [] |
| logo desktop/dark: header lockup file per theme, ≥44px high, link has accessible name, header fits; footer full logo tagline cap-height ≥7px (en+ur) | PASS | [] |
| logo tablet/light: header lockup file per theme, ≥44px high, link has accessible name, header fits; footer full logo tagline cap-height ≥7px (en+ur) | PASS | [] |
| logo tablet/dark: header lockup file per theme, ≥44px high, link has accessible name, header fits; footer full logo tagline cap-height ≥7px (en+ur) | PASS | [] |
| logo mobile/light: header lockup file per theme, ≥36px high, link has accessible name, header fits; footer full logo tagline cap-height ≥7px (en+ur) | PASS | [] |
| logo mobile/dark: header lockup file per theme, ≥36px high, link has accessible name, header fits; footer full logo tagline cap-height ≥7px (en+ur) | PASS | [] |
| language switch lands on equivalent page (12/12) | PASS |  |
| en: logo link→/en/; active nav = About | PASS |  |
| ur: logo link→/ur/; active nav = About | PASS |  |
| logo link has accessible name (light) | PASS | ['دی ایس جے اکیڈمی'] |
| logo link has accessible name (dark) | PASS | ['دی ایس جے اکیڈمی'] |
| manual Dark persists across pages and new tab/session | PASS |  |
| Auto follows Karachi time (05:59 dark, 06:00 light, 17:59 light, 18:00 dark PKT) | PASS | [True, True, True, True] |
| en home: scrolling programme strip has visible text mid-animation | PASS |  |
| ur home: scrolling programme strip has visible text mid-animation | PASS |  |
| mobile menu: opens, Escape closes, link navigates and menu is closed afterwards | PASS |  |
| mobile en About: founder.jpeg shown, alt names M. Bilal, ratio 3:4 | PASS | {'s': 'http://localhost:8765/assets/img/founder.jpeg', 'a': 'M. Bilal, founder of The SJ Academy, standing beside the Academy sign', 'r': 0.75, 'w': 354.796875} |
| mobile ur About: founder.jpeg shown, alt names M. Bilal, ratio 3:4 | PASS | {'s': 'http://localhost:8765/assets/img/founder.jpeg', 'a': 'ایم بلال، دی ایس جے اکیڈمی کے بانی، اکیڈمی کے سائن کے ساتھ', 'r': 0.7500168157664626, 'w': 348.453125} |
| en form: validation errors shown, "not active" notice (no false success), entries kept | PASS | {'st': 'This form isn’t active yet. Please call or WhatsApp 0312 283 3429.', 'v': 'Hello', 'fs': 16.8, 'dir': 'ltr', 'ta': 'start', 'ic': False} |
| ur form: validation errors shown, "not active" notice (no false success), entries kept | PASS | {'st': 'یہ فارم ابھی فعال نہیں ہے۔ براہِ کرم کال یا واٹس ایپ کریں: 0312 283 3429', 'v': 'Hello', 'fs': 27.376, 'dir': 'rtl', 'ta': 'start', 'ic': True} |
| ur contact: icons right of text; form labels larger, RTL, start(right)-aligned | PASS | {'st': 'یہ فارم ابھی فعال نہیں ہے۔ براہِ کرم کال یا واٹس ایپ کریں: 0312 283 3429', 'v': 'Hello', 'fs': 27.376, 'dir': 'rtl', 'ta': 'start', 'ic': True} |
| ur admissions: step numbers on far right, vertically centred | PASS | [[True, True], [True, True], [True, True], [True, True]] |
| contact links: tel, WhatsApp, Maps, Instagram, Facebook exact | PASS |  |
| keyboard: skip link first, visible focus outline | PASS | ('skip', 3) |
| reduced motion: content visible, marquee stopped | PASS | [True, 'none'] |

## Important note about this report

The website now uses **Gulzar as its primary Urdu font**, with Qamri as a fallback. The run recorded above checked Qamri, so it does not prove that Gulzar loaded correctly. The `qa.py` check has been updated to look for Gulzar. Run the QA command in [README.md](README.md) to generate fresh results and screenshots.

The form-related rows in this old report also describe an earlier version of the form. The current website validates the enquiry and opens a pre-filled WhatsApp message; the visitor reviews it and presses Send in WhatsApp. The current automated test checks the generated WhatsApp link, not actual message delivery.

## Not performed
- Safari/Firefox and real phones or tablets; screen-reader testing; Lighthouse/CLS measurement.
- Reachability of external sites (maps, Instagram, Facebook) and real tel/WhatsApp hand-off: sandbox has no general internet, so only the link targets were checked. The Google Maps embed itself was not rendered.
- Automatic detection of clipped Urdu dots/diacritics: only visual review of sample screenshots in qa-evidence/.
- Actual WhatsApp message delivery was not tested. The current form opens a pre-filled WhatsApp message; the visitor must press Send. Automated checks inspect the generated link only.
- Independent verification (the project is not independently verified or accepted).
- Logo legibility is judged from measured pixel sizes and a visual look at sample screenshots only.


## Latest CI verification — 28 December 2026

The following results were retrieved from GitHub Actions after pull request #13 was merged. They supplement the historical run above; they do not replace it or imply that every browser/device has been independently tested.

| Workflow | Run | Result | Scope |
|---|---:|---|---|
| SJ Academy quality checks | [#74](https://github.com/DarkPrince94/the-sj-academy/actions/runs/52165640861) | **74 passed, 0 failed** | Full Playwright website QA on the pull-request commit `35dd25b857bfabfccfa60ba9594973a4899bf6e7143da4cfd7cd4553f38303b4`. |
| Build, verify and deploy SJ Academy to GitHub Pages | [#17](https://github.com/DarkPrince94/the-sj-academy/actions/runs/52166505407) | **All jobs successful** | Post-merge full website QA: 74 passed, 0 failed; actual Pages-path smoke test: 86 passed, 0 failed; publish job completed successfully. |

Deployment run #17 tested commit `405867a25d161ed40da530835c2cfe6fba8b0baa858b14e6c77437a2618965cd` on `main`. The Pages-path test checked all 12 English/Urdu pages, canonical URLs, stylesheet paths and browser requests under `/the-sj-academy`.

### Current limitations remain

- The successful CI run uses headless Chromium. It does not establish Safari/Firefox compatibility or testing on physical phones/tablets.
- Screen-reader testing and an independent accessibility audit remain outstanding.
- CI verifies the generated WhatsApp hand-off link, not successful message delivery.
- Third-party destinations and the embedded map are not fully validated by the automated test.
- Search Console indexing, search impressions, clicks and rankings have not yet been measured.
- The historical 68-check report above remains historical evidence; the current CI totals are reported separately rather than rewriting the old run.
