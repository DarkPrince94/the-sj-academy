# The SJ Academy website

The SJ Academy website is the official website of an educational academy in Karachi, Pakistan. It has six pages in two languages: English and Urdu.

This repository contains the website's source files, approved text, images, build instructions and quality checks.

**Website:** https://darkprince94.github.io/the-sj-academy/

## Start here

- New to the project? Read this file first.
- Want to know where something lives? Open [CODE-MAP.md](CODE-MAP.md).
- Want to see what changed? Open [CHANGES.md](CHANGES.md).
- Want to understand the last recorded test run? Open [QA-REPORT.md](QA-REPORT.md).
- Want the full project decisions and history? Open the [Master Development Log](src/content/The_SJ_Academy_Master_Development_Log_v1.3.md).
- Want the approved text for About, Academics and Skills & Training? Open [the approved copy](src/content/SJ_Academy_About_Academics_Skills_Training_Final_Copy.md).
- Prefer Urdu? Start with the [Urdu documentation guide](docs/ur/README.md).
- Using an AI coding assistant? Read [AGENTS.md](AGENTS.md) first.

## The website, in simple words

Think of this repository as the website's workshop:

1. We keep the words, pictures, fonts and design rules in `src/`.
2. The program `build.py` puts those pieces together.
3. The finished website is placed in `dist/`.
4. GitHub Actions checks the website and only publishes it if all required checks pass.

**Important:** Files inside `dist/` are made by the build program. Do not edit them by hand. Change the source files, then build the website again.

## Pages and languages

There are six pages, each in English and Urdu:

- Home
- About
- Academics
- Skills & Training
- Admissions
- Contact

That makes 12 language pages in total.

## Build the website on your computer

You need Python 3.11 or newer.

1. Open Terminal.
2. Move into the folder where this repository is saved. For example, if it is on your Desktop:

   ```bash
   cd ~/Desktop/the-sj-academy
   ```

3. Install the tools the build program needs:

   ```bash
   python3 -m pip install -r requirements.txt
   ```

4. Build the website:

   ```bash
   python3 build.py
   ```

5. The finished website will be in the `dist/` folder.

If the build finishes without an error, the files have been generated. This alone does not mean every page has passed browser testing.

## Preview the website

Run this command from the repository folder:

```bash
python3 -m http.server 8000 --directory dist
```

Then open http://localhost:8000/ in your browser.

To stop the local server, return to Terminal and press `Control + C`.

Do not double-click an HTML file to preview the site. The website expects to be opened through a local web server.

## Run the quality checks

The full automated browser checks use Playwright and Chromium. Install them with:

```bash
python3 -m pip install playwright
python3 -m playwright install chromium
python3 qa.py
```

The checks examine page structure, links, SEO information, images, colour contrast, layouts, language switching, menus, forms and other important behaviour. They also create a report and screenshots.

The report in this repository is a record of an earlier run. Read its notes before treating it as proof of the current code. The Urdu font check in `qa.py` checks Gulzar, the website's current primary Urdu font. Run the checks again to create fresh evidence.

### Check the real GitHub Pages path

GitHub Pages hosts this repository under `/the-sj-academy`. To test that exact path locally, build with the same settings used for deployment:

```bash
SITE=https://darkprince94.github.io BASE_PATH=/the-sj-academy python3 build.py
python3 qa_base_path.py
```

This extra browser check verifies that all 12 language pages, their images, stylesheets, canonical URLs and language switching work under the project path.

## Where to make common changes

- **Website wording:** `src/content/`
- **Photos and pictures:** `src/assets/img/`
- **Logos:** `src/assets/logo/`
- **Fonts:** `src/assets/fonts/`
- **Colours, spacing and page design:** `src/css/style.css`
- **Menus, language behaviour and forms:** `src/js/`
- **How pages are assembled:** `build.py`
- **Full browser QA:** `qa.py`
- **GitHub Pages path QA:** `qa_base_path.py`

The Home, Admissions and Contact copy, along with SEO information, is read from the Master Development Log. The About, Academics and Skills & Training pages use the approved copy document.

## Publishing the website

The project uses GitHub Pages. The workflows are in `.github/workflows/`.

When a Pull Request targets `main`, GitHub Actions runs the full build and browser QA.

When changes reach `main`, the publishing workflow:
1. Runs the same full QA workflow.
2. Builds the site with the real `/the-sj-academy` project path.
3. Tests the pages and assets under that path.
4. Uploads the verified website.
5. Deploys it to GitHub Pages.

If a required check fails, deployment stops. You normally do not need to upload the contents of `dist/` yourself. In the repository's GitHub settings, Pages should use **GitHub Actions** as its publishing source.

## AI-assisted development

This repository includes shared instructions so different AI coding assistants follow the same project rules:

- [AGENTS.md](AGENTS.md) is the common instruction guide for coding agents.
- [CLAUDE.md](CLAUDE.md) points Claude to the project's binding rules and working method.
- [.github/copilot-instructions.md](.github/copilot-instructions.md) gives GitHub Copilot repository-specific guidance.

Suggested roles:
- **ChatGPT:** planning, explaining trade-offs and reviewing proposed changes.
- **Claude:** independent audits and implementation proposals.
- **GitHub Copilot:** inline code explanations, completions and coding assistance in the editor.

These tools are optional; no paid AI service is required by the repository. AI output is not approval: verify it against the project rules and tests. AI agents must not merge or deploy changes automatically.

## Useful settings

These settings can be supplied before running `build.py`:

- `SITE`: the website's public origin, used for canonical links and sitemap information.
- `BASE_PATH`: the folder path where the website is hosted. GitHub Pages sets this to `/the-sj-academy`.
- `FORM_ENDPOINT`: an optional form destination. If it is not configured, the website uses its WhatsApp enquiry flow instead of sending the form to a server.
- `OUT`: a different folder for the generated website.
- `HEADER_LOGO=full`: uses the full logo in the header instead of the shorter header version.

## A few important rules

- Do not make up Academy fees, results, testimonials, staff numbers or services.
- Keep the English and Urdu versions consistent in meaning, but write each language naturally.
- Do not change approved Academy wording without the owner's approval.
- Keep passwords, access tokens and other secrets out of Git.
- Keep the project history. If an old note is no longer current, explain that it is historical instead of pretending it never existed.
- Do not merge or deploy a Pull Request without the owner's explicit instruction.

## Documentation languages

The main project documents are in English. Their beginner-friendly Urdu companions are in [docs/ur/](docs/ur/README.md). The detailed Master Development Log remains the main historical record; the Urdu project guide explains how to use it without duplicating hundreds of lines of approved bilingual copy.
