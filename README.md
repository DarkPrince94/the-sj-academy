# The SJ Academy website: source and build
Generates the bilingual (English/Urdu) static website into `dist/`. Everything needed is in this folder.

## Build (beginner steps)
1. Install Python 3.10 or newer.
2. In this folder run: `pip install -r requirements.txt`
3. Run: `python3 build.py`. The finished site appears in `dist/`.
4. Preview: `python3 -m http.server 8000 --directory dist`, then open http://localhost:8000/ (the site must be served from the root of a web server; opening files directly will not work).
5. Deploy: upload the *contents* of `dist/` to the root of your web host.

## Settings (optional, set before running build.py)
- `SITE=https://your-domain` replaces the placeholder `https://YOUR-DOMAIN` in canonical links, hreflang, sitemap and structured data. The placeholder is intentional until the domain is confirmed.
- `FORM_ENDPOINT=https://...` turns the enquiry form on. Without it the form validates but sends nothing and says so.
- `OUT=/some/folder` changes the output folder.
- `HEADER_LOGO=full` shows the full logo (with tagline) in the header instead of the default tagline-free lockup.

## Common edits
- Replace the founder photo: overwrite `src/assets/img/founder.jpeg` and rebuild (filename must stay the same).
- Change wording: edit `src/content/` (Home, Admissions and Contact come from the Master Development Log; About, Academics and Skills & Training from the Final Copy .md). Keep their formatting.
- Colours, spacing: `src/css/style.css`. Behaviour: `src/js/`.

## Quality checks
`pip install playwright && playwright install chromium && python3 qa.py` runs 50+ automated checks (SEO, links, layout in 3 screen sizes x 2 themes x 2 languages, language and theme switching, menu, form) and rewrites `QA-REPORT.md` and `qa-evidence/`.

Fonts: Anton and Inter are open-licence (OFL). AA Sameer Qamri came without licence text; use was approved by the owner.


## GitHub Pages deployment
This repository includes `.github/workflows/pages.yml`. Push the source files to the `main` branch and GitHub Actions builds the site with `BASE_PATH=/the-sj-academy` and the GitHub Pages site origin, then deploys `dist/`. Do not upload either ZIP as a website file. In GitHub, open **Settings → Pages** and set **Build and deployment → Source** to **GitHub Actions**.

`BASE_PATH` is optional. Leave it empty for root-domain/local hosting. For this repository it is set by the workflow to `/the-sj-academy`, so internal links and assets work at the GitHub project-site URL.
