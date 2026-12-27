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
| `qa-evidence/` | Screenshots saved by automated quality checks. |
| `dist/` | Finished website created by `build.py`. Do not edit this folder by hand. |

## Important files

| File | What it does |
|---|---|
| `README.md` | Starting guide for the whole project. |
| `build.py` | Combines approved text, pictures, styles and scripts to build the website. |
| `qa.py` | Opens the built website in a browser and checks it automatically. |
| `requirements.txt` | Lists the Python tools needed by the build. |
| `CHANGES.md` | Readable history of important project changes. |
| `QA-REPORT.md` | QA results saved in the repository. |
| `src/content/The_SJ_Academy_Master_Development_Log_v1.3.md` | Main record of decisions, approved content, implementation and release history. |
| `src/content/SJ_Academy_About_Academics_Skills_Training_Final_Copy.md` | Approved English and Urdu copy for About, Academics and Skills & Training. |

## How a page is made

1. Approved wording is read from `src/content/`.
2. `build.py` combines it with images, styles and JavaScript.
3. Finished pages are written into `dist/`.
4. GitHub Actions can publish those files to GitHub Pages.

## GitHub Actions

- `.github/workflows/qa.yml` runs quality checks for pull requests and pushes to `main`.
- `.github/workflows/deploy.yml` builds and publishes the website when changes are pushed to `main`, or when started manually.

## Fonts

Gulzar is the primary Urdu font. AA Sameer Qamri is the fallback. Anton and Inter are used for English typography. Original font files stay in `src/assets/fonts/`.
