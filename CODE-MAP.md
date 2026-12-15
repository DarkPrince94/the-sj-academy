# Code map
| Path | What it is |
|---|---|
| `build.py` | The generator (reads `src/`, writes `dist/`). Sections in order: settings and paths; copy parser (`D`, `G`, `KV`) reading Home/Admissions/Contact from the log; SEO table parser (log section 8.1); `M` interface text per language; page builders `home()`, `admissions()`, `contact()`, `dedicated()` (About/Academics/Skills, parsed by `parse_cp()`); `layout()` (head, SEO tags, header, footer, schema); asset step (fonts, optimised photos, logo variants, favicon, social image); sitemap, robots, 404, root page |
| `src/content/` | Approved copy: Master Development Log v1.3 and the final About/Academics/Skills copy |
| `src/assets/img/` | Photos incl. `founder.jpeg` (originals; build resizes to max 1600px) |
| `src/assets/logo/` | Original logo files. Build crops the clean one, makes the white-lettered dark-edition logo, and cuts the tagline-free header lockups (`logo-header-*.png`) |
| `src/assets/fonts/` | AA Sameer Qamri (TTF, converted to WOFF2), Anton, Inter |
| `src/css/style.css` | Themes (`:root`, `[data-theme=dark]`, `.inv` bands), layout, RTL rules, Urdu sizing |
| `src/js/theme.js` | Auto/Light/Dark and the Karachi-time schedule (loads in `<head>`, no flash) |
| `src/js/site.js` | Language memory, mobile menu, scroll reveal, form validation and submission |
| `qa.py` | Automated checks; writes `QA-REPORT.md`, `qa-evidence/` |
| `dist/` | Generated site (not edited by hand) |
