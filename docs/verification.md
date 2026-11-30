# Verification record

The source captures were refreshed from the deployed [Alwaysdata application](https://rohaan2802.alwaysdata.net/index.html) on 1 December 2026 (Pakistan time). The [capture manifest](live_captures/capture_manifest.json) records the exact UTC time, page URLs, and HTTP status. All eight pages returned HTTP 200. Each page was captured as a desktop overview, a 390 × 844 mobile view, and a desktop interaction or lower-page view. These are saved browser states; they do not prove every database write still works at a later date.

The 24 originals are in `live_captures/`. The portfolio builder frames each complete mobile original without cropping and exports all 24 full gallery images at 1440 × 900. It also produces 960 × 600 previews focused on the relevant workspace or top mobile controls. A preview is a reading aid; selecting it opens the complete capture. `portfolio/gallery.json` defines the shared README and webpage order, titles, captions, and original page addresses.

The evidence states were selected for distinct information. Complaints shows a code lookup, a mobile treatment lookup and the treatment form. Reports shows the Q1 consultant/team result and the separate Q12 staff-count result. The gallery check compares desktop evidence pairs at reduced resolution to flag near-duplicate states.

## Local checks

| Check | Result |
| --- | --- |
| Live page responses | 8 of 8 HTTP 200 during capture |
| Full and preview images | 24 of each, expected dimensions and valid PNG data; complete captures checked pixel-for-pixel against originals |
| README/webpage parity | 24 matching figures in the same order |
| Browser layouts | 1440 × 900, 1366 × 768, 1280 × 800, 1024 × 768, 390 × 844, 320 × 720 |
| Themes and controls | Light and dark; menu, active section, search, category filter, gallery viewer, previous/next, keyboard, swipe, zoom, horizontal table slider and Back to Top |
| JavaScript syntax | Application scripts and case-study script pass `node --check` |
| API failure handling | GET demo fallback remains; failed POST/PUT/DELETE reject; successful write returns data |
| Sample-data disclosure | Read-only fallback creates a persistent notice in the application |

Run `python -m pip install -r requirements-portfolio.txt`, `python tests/verify_portfolio.py`, and `node tests/api-failure.test.js` from the repository root to repeat the automated checks. The static case study needs Python and Pillow for figure generation. The browser test uses Playwright with Microsoft Edge.

PHP is not installed in the local environment used for this review, so PHP linting and a local PHP/MySQL integration run were not completed. The deployed site was opened for capture, including a populated Reports result, but its authentication and write paths were not exercised. The static case study is located in `/docs` for GitHub Pages publishing.
