# Project change history

This is a short, readable history of the important changes—not a list of every small edit. For full decisions and technical details, read the [Master Development Log](src/content/The_SJ_Academy_Master_Development_Log_v1.3.md).

## 15 December 2026 — Website foundation and GitHub Pages

- Added the Academy founder's approved photograph to the About page.
- Made the build work from the repository folder without temporary computer-specific paths.
- Added automated quality checks, a report and screenshot evidence.
- Added support for the `/the-sj-academy` project-site path on GitHub Pages.
- Added the GitHub Pages deployment workflow.
- Confirmed the tagline-free header logo; the full logo remains in the footer and elsewhere.
- Fixed desktop and mobile navigation visibility.
- Added the Academy's public email address and WhatsApp enquiry flow.

Some notes written on this date say work was still pending. That was true at the time. Later entries below record the final outcome.

## 18 December 2026 — Urdu typography

- Adopted Gulzar as the primary Urdu font and kept the existing fallback.
- Refined Urdu text sizes, spacing, weight and navigation.
- Adjusted the Admissions closing panel while leaving its middle explanatory paragraph unchanged.
- Automated checks passed for pull request #10 (GitHub Actions run #60).

## 18 December 2026 — Homepage closing panel

- Applied the matching typography treatment to the Home page closing panel only.
- Pull request #11 was merged into `main`.
- Pre-merge and post-merge checks passed (runs #64 and #65).
- GitHub Pages deployment run #12 completed successfully.
- The owner reviewed the local preview and approved the release.

## 28 December 2026 — QA-gated deployment and development safeguards

- Merged pull request [#13](https://github.com/DarkPrince94/the-sj-academy/pull/13) into `main` using squash merge.
- Added reusable full-site QA, a deployment workflow that waits for QA, and a browser smoke test for the actual `/the-sj-academy` Pages path.
- Added weekly Dependabot checks, shared AI-agent instructions, Claude and Copilot guidance, and a pull-request checklist.
- Activated the `Protect main — require QA` ruleset: pull requests are required, `build-and-test` is a required status check, force pushes are blocked and branch deletion is restricted.
- Pre-merge QA run #74: 74 passed, 0 failed.
- Post-merge deployment run #17: full website QA 74 passed, 0 failed; Pages-path QA 86 passed, 0 failed; publish job completed successfully.
- The workflow deployed commit `405867a25d161ed40da530835c2cfe6fba8b0baa858b14e6c77437a2618965cd` to GitHub Pages.
- No approved website copy, design, imagery, fonts, navigation or public contact details were changed in PR #13.

## Current status

**Website release: live and maintained.** The site is deployed on GitHub Pages. The development workflow now gates publishing on successful QA. Search Console setup, external search visibility measurement, cross-browser/real-device checks and independent accessibility review remain separate follow-up work.

The automated checks are not a claim of independent visual testing across every browser or physical device. See [QA-REPORT.md](QA-REPORT.md) for the exact scope and limitations.

## How to read this history

- **Implemented:** the change was added to the project.
- **Tested:** a stated test was run; check which test and when.
- **Deployed:** the publishing workflow completed.
- **Independently verified:** someone other than the person who made the change checked it.
- An old note saying something was pending describes that earlier date, not necessarily the current status.
