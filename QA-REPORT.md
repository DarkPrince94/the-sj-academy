# QA report — release verification history
**Latest release QA:** 74 passed, 0 failed — GitHub Actions run #26, commit `dbb1c6cfc3eaf316442b1fe7aa8df1520898a45a5365196034458cbef5fa3bdc`. Build, QA and artifact upload all succeeded. See https://github.com/DarkPrince94/the-sj-academy/actions/runs/49626483547.

The earlier 72-pass result (run #10) remains below as historical evidence for the preceding menu-fix release.

**Important:** The detailed 68-check table below is the earlier pre-PR #2 report retained as historical evidence. The final run added explicit desktop-link visibility and tablet/mobile menu-panel visibility assertions (four additional checks), producing 72 passed, 0 failed. The final run's fresh QA-REPORT and screenshots are in the GitHub Actions artifact `sj-academy-qa-evidence` (ID `16903380924`). The owner subsequently confirmed the live menu works and accepted the website.

Historical report status at the time it was generated: tested by build author; not independently verified; not yet owner-accepted.
Environment: headless Chromium 158.0.8127.107 via Playwright, build served locally from dist/. Reported by the build author; not independently verified.
Result: 68 passed, 0 failed.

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
| desktop/light: Qamri font loaded on Urdu pages | PASS | [] |
| desktop/dark: 12 pages no horizontal overflow (page-level and element-level), theme applied, no broken images | PASS | [] |
| desktop/dark: no console errors / failed requests | PASS | [] |
| desktop/dark: Qamri font loaded on Urdu pages | PASS | [] |
| tablet/light: 12 pages no horizontal overflow (page-level and element-level), theme applied, no broken images | PASS | [] |
| tablet/light: no console errors / failed requests | PASS | [] |
| tablet/light: Qamri font loaded on Urdu pages | PASS | [] |
| tablet/dark: 12 pages no horizontal overflow (page-level and element-level), theme applied, no broken images | PASS | [] |
| tablet/dark: no console errors / failed requests | PASS | [] |
| tablet/dark: Qamri font loaded on Urdu pages | PASS | [] |
| mobile/light: 12 pages no horizontal overflow (page-level and element-level), theme applied, no broken images | PASS | [] |
| mobile/light: no console errors / failed requests | PASS | [] |
| mobile/light: Qamri font loaded on Urdu pages | PASS | [] |
| mobile/dark: 12 pages no horizontal overflow (page-level and element-level), theme applied, no broken images | PASS | [] |
| mobile/dark: no console errors / failed requests | PASS | [] |
| mobile/dark: Qamri font loaded on Urdu pages | PASS | [] |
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

## Not performed
- Safari/Firefox and real phones or tablets; screen-reader testing; Lighthouse/CLS measurement.
- Reachability of external sites (maps, Instagram, Facebook) and real tel/WhatsApp hand-off: sandbox has no general internet, so only the link targets were checked. The Google Maps embed itself was not rendered.
- Automatic detection of clipped Urdu dots/diacritics: only visual review of sample screenshots in qa-evidence/.
- Historical limitation before PR #4: form delivery had no destination configured. This was superseded by the WhatsApp hand-off in PR #4; the website opens WhatsApp with a prefilled enquiry and the visitor must press Send.
- Independent verification (the project is not independently verified or accepted).
- Logo legibility is judged from measured pixel sizes and a visual look at sample screenshots only.


## Final release QA addendum — 15 December 2026

- Workflow: [SJ Academy quality checks, run #10](https://github.com/DarkPrince94/the-sj-academy/actions/runs/49587217666)
- Source commit: `858834d2cc2df8bb877bb940612b22dfd30ad834046b4f2af616f04341862df1`
- Result: **72 passed, 0 failed**.
- The bilingual build succeeded; Playwright responsive/content QA succeeded; the report and screenshots uploaded as artifact `sj-academy-qa-evidence` (ID `16903380924`).
- Added assertions: all six desktop navigation links are visibly rendered and hamburger hidden; tablet and mobile menu buttons are visible; opened menu panel occupies a visible viewport area; Escape closes; link navigation succeeds and closes the menu.
- Owner subsequently checked the live site and confirmed the menu works. The full website was then declared complete and accepted.
- Limits remain: Safari/Firefox, full physical-device matrix, screen readers, Lighthouse/Core Web Vitals, exhaustive Urdu glyph clipping review, real WhatsApp app launch/message delivery and rendered Google Maps embed were not covered by this workflow. The WhatsApp form is live as a hand-off; the visitor must review and press Send. The website does not directly transmit or store the enquiry.


## Latest contact-release QA addendum — 15 December 2026

- Workflow: [SJ Academy quality checks, run #26](https://github.com/DarkPrince94/the-sj-academy/actions/runs/49626483547)
- Source commit: `dbb1c6cfc3eaf316442b1fe7aa8df1520898a45a5365196034458cbef5fa3bdc`
- Result: **74 passed, 0 failed**.
- Evidence artifact: `sj-academy-qa-evidence`, ID `16921940397`.
- Additional contact assertions cover required-field validation, the exact WhatsApp destination and encoded enquiry hand-off, email links/details on English and Urdu pages, footer email, and Urdu email direction/order.
- Deployment: [GitHub Pages deployment workflow run #6](https://github.com/DarkPrince94/the-sj-academy/actions/runs/49626483522) completed successfully from the same merge commit.
- Scope limitation: this is automated validation of the hand-off request and page content. It does not establish that the WhatsApp application launches or that a visitor sends/delivers the message on a physical device. The website does not store or directly transmit enquiry submissions.
