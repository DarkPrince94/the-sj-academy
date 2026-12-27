# Code map

A simple map of the repository. It tells you where to look; it does not explain every line of code.

## Main folders

| Place | What you will find there |
|---|---|
| `src/content/` | Approved website wording and the Master Development Log. |
| `src/assets/img/` | Academy photographs and website images. |
| `src/assets/logo/` | Original logo files. |
| `src/assets/fonts/` | Font files used by the website. |
| `src/css/` | Colours, page layout, spacing, responsive design and Urdu right-to-left styling. |
| `src/js/` | Theme, language menu, mobile menu and enquiry-form behaviour. |
| `.github/workflows/` | Instructions GitHub Actions follows to test and publish the website. |
| `.github/ISSUE_TEMPLATE/` | Templates for reporting problems and suggesting work (when present). |
| `qa-evidence/` | Screenshots saved by automated quality checks. |
| `dist/` | Finished website created by `build.py`. Do not edit this folder by hand. |

## Important files

| File | What it does |
|---|---|
| `README.md` | Starting guide for the whole project. |
| `build.py` | Combines approved text, pictures, styles and scripts to build the website. |
| `qa.py` | Opens the built website in a browser and checks it automatically. |
| `qa_base_path.py` | Checks that the site works under the real GitHub Pages project path. |
| `requirements.txt` | Lists the Python tools needed by the build. |
| `.gitignore` | Keeps generated files and local computer clutter out of Git. |
| `.github/dependabot.yml` | Schedules dependency update checks. |
| `AGENTS.md` | Shared rules for AI coding agents. |
| `CLAUDE.md` | Points Claude to the project's binding instructions. |
| `.github/copilot-instructions.md` | Repository-specific instructions for GitHub Copilot. |
| `.github/PULL_REQUEST_TEMPLATE.md` | Checklist shown when someone opens a Pull Request. |
| `CHANGES.md` | Readable history of important project changes. |
| `QA-REPORT.md` | QA results saved in the repository. |
| `src/content/The_SJ_Academy_Master_Development_Log_v1.3.md` | Main record of decisions, approved content, implementation and release history. |
| `src/content/SJ_Academy_About_Academics_Skills_Training_Final_Copy.md` | Approved English and Urdu copy for About, Academics and Skills & Training. |

## How a page is made

1. Approved wording is read from `src/content/`.
2. `build.py` combines it with images, styles and JavaScript.
3. Finished pages are written into `dist/`.
4. GitHub Actions tests the result and publishes it to GitHub Pages only after the required checks pass.

## GitHub Actions

- `.github/workflows/qa.yml` runs full quality checks for Pull Requests and can also be called by the publishing workflow.
- `.github/workflows/deploy.yml` waits for full QA, builds and tests the real `/the-sj-academy` path, then publishes the verified website.
- `.github/dependabot.yml` asks Dependabot to check Python packages and GitHub Actions weekly.

## Fonts

Gulzar is the primary Urdu font. AA Sameer Qamri is the fallback. Anton and Inter are used for English typography. Original font files stay in `src/assets/fonts/`.
