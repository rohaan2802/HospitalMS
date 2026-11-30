# Project guide

## What the project demonstrates

Hospital_MS connects a responsive browser interface to a PHP API and a seeded MySQL relational model. The browser has eight operational workspaces: dashboard, patients, doctors, nurses, wards, complaints, reviews, and reports. The reporting screen exposes 12 queries from the assignment brief. The case study in `docs/index.html` is a separate static presentation of the project and its live-site evidence.

## Request path

1. An HTML page loads the shared design system in `css/global.css`, its page styles, `js/api.js`, and the page controller.
2. The page controller calls `API.get`, `API.post`, `API.put`, or `API.del` with a relative `api/*.php` endpoint.
3. The endpoint reads settings through `config/db.php`, connects with PDO, and returns JSON. The maintained database import is `sql/mysql_schema.sql`.
4. The page controller renders the returned rows, metadata, validation messages, or report table.

The read-only fallback in `js/api.js` allows a local static preview when PHP is unavailable. It now shows a visible sample-data notice. Failed writes reject with an error; the UI does not claim a save succeeded when the API failed. This behavior is covered by `tests/api-failure.test.js`.

## Database model

The MySQL schema creates 14 tables. `specialty` and `ward` describe clinical areas. `staff`, `doctor`, `consultant`, and `nurse` represent people and subtypes. `care_unit` and `bed` represent capacity. `patient` records admission and assignments. `complaint`, `treatment`, and `patient_complaint_treatment` represent treatment history. `doctor_experience` and `performance_review` support staffing context and reporting.

Keys and foreign keys connect these tables. A unique patient bed assignment prevents two current patient rows from pointing to the same bed. Date and category checks constrain several record types. See [entity mapping](ENTITY_MAPPING.md), [table descriptions](TABLE_DESCRIPTIONS.md), and the [editable ER diagram](archive/entity_relationship_diagram.drawio) for the source model.

## Demonstration path

| Step | Action | Visible result |
| --- | --- | --- |
| 1 | Open Dashboard | Occupancy, staffing counts and recent activity |
| 2 | Open Patients and inspect the admission form | Ward, bed, doctor and consultant controls |
| 3 | Compare Doctors and Nurses | Staff subtype and assignment workflows |
| 4 | Open Complaints and Reviews | Treatment history and performance review forms |
| 5 | Compare Reports Q1 and Q12 | Consultant/team rows and a separate staff position count table on the deployed site |

The saved [capture manifest](live_captures/capture_manifest.json) records 24 screenshots from the deployed Alwaysdata app: desktop, mobile and workflow views for each of the eight pages. The Complaints set shows the code lookup, mobile treatment lookup and treatment form. The Reports set shows Q1 teams and Q12 staff counts. The gallery builder uses those originals to create complete 1440 × 900 images and focused 960 × 600 previews, with the same figure order and captions in the README and case study. The previews magnify useful areas; the full images preserve every part of the capture.

## Reproduce and inspect

1. Use MySQL 8 and PHP 8 with PDO MySQL to run the application. Set the `DB_*` environment variables described in `.env.example`, import `sql/mysql_schema.sql`, and run `./run.ps1` from PowerShell.
2. Open `Hospital_MS.code-workspace` in VS Code for build, API check, browser check, and PHP demo tasks.
3. Install `requirements-portfolio.txt`; run `python tools/generate_portfolio.py` to rebuild the case study from saved captures. The browser check uses Playwright with Microsoft Edge.
4. Run `node tests/api-failure.test.js` and `python tests/verify_portfolio.py`. Results and boundaries are recorded in [verification](verification.md).

The original coursework brief, milestone SQL, reports, ER diagram, and earlier captures are preserved under [archive](archive/README.md). They are useful provenance, while `sql/mysql_schema.sql` and `api/reports.php` are the maintained implementation. The archived SQL Server style report queries are not the MySQL import.

## Current boundary

The authentication endpoint is disabled and `requireAuth()` does not enforce access. This is a controlled educational demo, not a clinical deployment. The static GitHub Pages case study cannot run PHP or MySQL. The saved screenshots reflect the live site at capture time; the local source and database were not re-deployed as part of the portfolio preparation.
