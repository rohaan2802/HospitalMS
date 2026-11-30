<div align="center">

# Hospital_MS

**Hospital operations interface, PHP API and relational MySQL model.**

[![PHP](https://img.shields.io/badge/PHP-API-176c66?logo=php&logoColor=white)](api/patients.php)
[![MySQL](https://img.shields.io/badge/MySQL-Seeded_schema-176c66?logo=mysql&logoColor=white)](sql/mysql_schema.sql)
[![PDO](https://img.shields.io/badge/PDO-Prepared_queries-176c66?logo=php&logoColor=white)](config/db.php)
[![JavaScript](https://img.shields.io/badge/JavaScript-Frontend-176c66?logo=javascript&logoColor=white)](js/api.js)
[![Pages](https://img.shields.io/badge/Pages-Case_study-176c66?logo=githubpages&logoColor=white)](https://rohaan2802.github.io/Hospital_MS/)
[![Source](https://img.shields.io/badge/GitHub-Repository-176c66?logo=github&logoColor=white)](https://github.com/rohaan2802/Hospital_MS)
[![Figures](https://img.shields.io/badge/Figures-24-176c66?logo=image&logoColor=white)](#screenshots)
[![Live demo](https://img.shields.io/badge/Live-Application-176c66?logo=googlechrome&logoColor=white)](https://rohaan2802.alwaysdata.net/index.html)
[![ER diagram](https://img.shields.io/badge/ER-Editable_diagram-176c66?logo=diagramsdotnet&logoColor=white)](docs/archive/entity_relationship_diagram.drawio)
[![Captures](https://img.shields.io/badge/Captures-24_live-176c66?logo=googlechrome&logoColor=white)](docs/live_captures/capture_manifest.json)
[![Reports](https://img.shields.io/badge/Reports-12_queries-176c66?logo=chartdotjs&logoColor=white)](api/reports.php)
[![Verified](https://img.shields.io/badge/Checks-Verified-176c66?logo=githubactions&logoColor=white)](docs/verification.md)
[![Workspace](https://img.shields.io/badge/VS_Code-Workspace-176c66?logo=visualstudiocode&logoColor=white)](Hospital_MS.code-workspace)

</div>

## Live Links

| What | Link |
| --- | --- |
| Repository | [https://github.com/rohaan2802/Hospital_MS](https://github.com/rohaan2802/Hospital_MS) |
| GitHub Pages | [https://rohaan2802.github.io/Hospital_MS/](https://rohaan2802.github.io/Hospital_MS/) |
| Live application | [https://rohaan2802.alwaysdata.net/index.html](https://rohaan2802.alwaysdata.net/index.html) |

## Contents

1. [Overview](#overview)
2. [What’s Inside](#inside)
3. [Project Breakdown](#architecture)
4. [Data Model](#model)
5. [Setup](#setup)
6. [Demo Walkthrough](#demo)
7. [Saved Results and Verification](#results)
8. [Limitations](#limits)
9. [Figure Index](#figure-index)
10. [Screenshots](#screenshots)
11. [About the Author](#author)

<a id="overview"></a>

## Overview

Ivor Paine Memorial Hospital is a database lab project presented as a responsive hospital operations app. The application accepts form input for patient admissions, staff records, complaints, treatments and reviews. Its maintained path contains eight operational pages, a PHP API, and a seeded MySQL model with 14 tables. The Reports workspace exposes 12 read-only queries; the case study records 24 captures from the deployed application.

| Measure | Saved project evidence |
| --- | --- |
| Operational pages | 8 browser workspaces |
| Database tables | 14 in the maintained MySQL schema |
| Report queries | 12 in the current PHP endpoint |
| Live captures | 24 across desktop, mobile and interaction states |

<a id="inside"></a>

## What’s Inside

The root HTML, CSS and JavaScript files make up the browser application. The api/ endpoints and config/db.php supply JSON responses through PDO. The sql/mysql_schema.sql file creates and seeds the current MySQL model. The docs/ folder contains entity notes, archived coursework, a recruiter guide, capture provenance and this static case study. The PHP app and the static case study serve different purposes and have different runtime requirements.

| Folder or file | Purpose |
| --- | --- |
| `api/`, `config/` | PHP endpoints and database connection |
| `css/`, `js/`, root HTML | Browser application |
| `sql/` | Maintained MySQL schema and reference queries |
| `docs/` | Case study, live captures, model notes and archive |
| `tools/` | Capture and case-study build scripts |
| `tests/` | Browser and API regression checks |
| [`Hospital_MS.code-workspace`](Hospital_MS.code-workspace) | VS Code project and runnable tasks |
| `run.ps1` | Local PHP launcher |
| `requirements-portfolio.txt` | Tested Python dependencies |

[Project guide](docs/PROJECT_GUIDE.md) · [Maintained API helper](js/api.js) · [Case-study source](tools/generate_portfolio.py)

<a id="architecture"></a>

## Project Breakdown

Page controllers call relative JSON endpoints through js/api.js. PHP endpoints connect through config/db.php and use PDO prepared statements for database operations. Read-only sample responses allow a static preview when PHP is absent, with a visible sample-data notice. Failed POST, PUT and DELETE calls report errors instead of success. The current MySQL report logic lives in api/reports.php; the archived SQL Server style query file is reference material.

| Workspace | Browser page | PHP endpoint | Main task |
| --- | --- | --- | --- |
| Dashboard | [`index.html`](index.html) | [`api/dashboard.php`](api/dashboard.php) | Occupancy, staffing and recent admissions |
| Patients | [`patients.html`](patients.html) | [`api/patients.php`](api/patients.php) | Admissions, assignments and records |
| Doctors | [`doctors.html`](doctors.html) | [`api/doctors.php`](api/doctors.php) | Team membership and consultant links |
| Nurses | [`nurses.html`](nurses.html) | [`api/nurses.php`](api/nurses.php) | Ward and care-unit assignments |
| Wards | [`wards.html`](wards.html) | [`api/wards.php`](api/wards.php) | Beds and ward capacity |
| Complaints | [`complaints.html`](complaints.html) | [`api/complaints.php`](api/complaints.php) | Complaints and treatments |
| Reviews | [`reviews.html`](reviews.html) | [`api/reviews.php`](api/reviews.php) | Doctor performance history |
| Reports | [`reports.html`](reports.html) | [`api/reports.php`](api/reports.php) | Twelve read-only report queries |

### Request flow

1. A browser page collects input and calls `js/api.js`.
2. A PHP endpoint validates the request and uses `config/db.php` to connect through PDO.
3. MySQL returns rows; PHP sends JSON; the page controller renders the result or an error.

### API request behavior

| Method | Used for | Observed contract |
| --- | --- | --- |
| GET | Lists, lookup metadata and reports | Read-only sample data is labelled when the API cannot be reached |
| POST | Create patients, staff, treatments and reviews | A failed request raises an error; no false success is shown |
| PUT | Update supported patient, staff and review records | The endpoint returns JSON after the database operation |
| DELETE | Remove supported records | The endpoint handles related rows where the implementation requires it |

<a id="model"></a>

## Data Model

The schema groups 14 tables into clinical areas, staff subtypes, capacity, patient care and performance history. Foreign keys connect wards to specialties, staff to doctor and nurse roles, doctors to consultant teams, patients to beds and care units, and treatments to complaints. A unique bed assignment and date checks express important rules. The bundled INSERT statements are educational sample data, not production patient records.

| Group | Tables | Role |
| --- | --- | --- |
| Clinical areas | `specialty, ward` | Specialty and ward ownership |
| People | `staff, doctor, consultant, nurse` | Staff identities and role-specific records |
| Capacity | `care_unit, bed` | Ward placement and bed availability |
| Patient care | `patient, complaint, treatment, patient_complaint_treatment` | Admission and treatment timeline |
| Performance | `doctor_experience, performance_review` | Experience and periodic reviews |

### Key constraints

| Rule | Schema area | Effect |
| --- | --- | --- |
| Unique specialty name | specialty.specialty_name | Prevents duplicate specialty labels |
| Ward ownership | ward.specialty_id | References the specialty table |
| Patient bed assignment | patient.bed_no | Unique and references an existing bed |
| Date order | patient and treatment dates | Discharge or end dates cannot precede start dates |
| Role categories | doctor.position and nurse.nurse_type | CHECK constraints restrict supported values |

[Entity mapping](docs/ENTITY_MAPPING.md) · [Table descriptions](docs/TABLE_DESCRIPTIONS.md) · [Editable ER diagram](docs/archive/entity_relationship_diagram.drawio)

<a id="setup"></a>

## Setup

Install PHP 8 with PDO MySQL and MySQL 8. Create an empty hospitaldb database, import sql/mysql_schema.sql, then set DB_HOST, DB_PORT, DB_NAME, DB_USER and DB_PASSWORD in the PowerShell session. The .env.example file is a reference; the app does not load it automatically. Run ./run.ps1 and open http://localhost:8000 for the PHP application. The separate static case study is docs/index.html and can be opened directly or served from GitHub Pages.

```powershell
mysql -u YOUR_USER -p -e 'CREATE DATABASE hospitaldb CHARACTER SET utf8mb4'
mysql -u YOUR_USER -p hospitaldb -e 'source sql/mysql_schema.sql'
$env:DB_NAME = 'hospitaldb'
$env:DB_USER = 'YOUR_USER'
$env:DB_PASSWORD = 'YOUR_PASSWORD'
./run.ps1
```

For the case-study builder and browser checks, install the pinned dependencies with `python -m pip install -r requirements-portfolio.txt`. The browser check uses Microsoft Edge; then run `python tools/generate_portfolio.py` and `python tests/verify_portfolio.py`.

<a id="demo"></a>

## Demo Walkthrough

The demo begins with occupancy and staffing on Dashboard, moves to the admission form and assignment controls on Patients, then compares staff and care workflows. It ends with two distinct Reports outputs: Q1 consultant teams and Q12 staff position counts. The walkthrough below states the action and observable result for each step. If PHP is unavailable locally, the app labels sample data and refuses writes.

| Step | Workspace | Observable result |
| --- | --- | --- |
| 1 | Dashboard | Inspect occupancy, staffing and recent activity |
| 2 | Patients | Open the admission form and inspect ward, bed and doctor controls |
| 3 | Doctors and Nurses | Compare team membership and ward assignments |
| 4 | Complaints and Reviews | Inspect treatment and performance workflows |
| 5 | Reports | Compare Q1 consultant/team rows with Q12 staff position counts |

<a id="results"></a>

## Saved Results and Verification

The repository contains 24 distinct browser captures from the deployed Alwaysdata application: desktop, mobile and workflow states for all eight pages. The Complaints captures show a code lookup, a mobile treatment lookup and a treatment form. The Reports captures show Q1 consultant teams and Q12 staff counts. Each live page returned HTTP 200 during capture. Full images preserve the source pixels; focused previews, titles and order match in the README and case study.

[Verification details](docs/verification.md) · [Capture manifest](docs/live_captures/capture_manifest.json) · [Live capture script](tools/capture_live.py)

The Reports screen exposes these 12 queries through `api/reports.php`:

| Query | Result |
| --- | --- |
| Q1 | Consultants and their team doctors |
| Q2 | Wards with sisters, care units and in-charge nurses |
| Q3 | Patients with complaints and treatments |
| Q4 | Junior houseman, patients and care-unit nurse |
| Q5 | Consultants with unique specialty |
| Q6 | Complaint, treatment and doctor experience |
| Q7 | Patients with more than one complaint |
| Q8 | Patients grouped by treatment within complaint |
| Q9 | Performance history for doctor |
| Q10 | Full medical details for patient |
| Q11 | Treatments for complaint between dates |
| Q12 | Staff positions and count |

### Report inputs

| Queries | Input | Purpose |
| --- | --- | --- |
| Q1–Q8 and Q12 | Query number | No additional filter is required |
| Q9 | Doctor number | Performance history for one doctor |
| Q10 | Patient number | Medical details for one patient |
| Q11 | Complaint code and date range | Treatments started during the selected period |

### Saved outputs

| Artifact | Location | What it contains |
| --- | --- | --- |
| Raw browser evidence | docs/live_captures/ | 24 original captures and an HTTP-status manifest |
| Recruiter figures | docs/portfolio/full/ and preview/ | 24 complete 1440 × 900 images and 24 focused 960 × 600 previews |
| Static case study | docs/index.html | Responsive page with searchable gallery and source links |
| Verification record | docs/verification.md | Checks, results and stated limits of local verification |

<a id="limits"></a>

## Limitations

GitHub Pages serves only the case study; it cannot run PHP or MySQL. The application has a disabled auth endpoint and a no-op requireAuth(), so deploy only for a controlled demo until authentication and access controls are implemented. Browser fallback GET data is illustrative and is not a database snapshot. The original report_queries.sql uses SQL Server GO syntax and is not the active MySQL import.

### Deployment boundaries

| Area | Current behavior | Practical implication |
| --- | --- | --- |
| Authentication | The current requireAuth() path does not enforce access | Use only as a controlled educational demo |
| Static hosting | GitHub Pages cannot execute PHP or MySQL | Serve the application on a PHP/MySQL host |
| Read fallback | GET sample rows are illustrative | Check the sample-data notice before treating rows as live |
| Archived SQL | Older report_queries.sql uses SQL Server GO batches | Import the maintained MySQL schema and use api/reports.php |

## Figure Index

1. [Dashboard — desktop overview](#figure-01)
2. [Dashboard — mobile layout](#figure-02)
3. [Dashboard — interaction](#figure-03)
4. [Patients — desktop overview](#figure-04)
5. [Patients — mobile layout](#figure-05)
6. [Patients — interaction](#figure-06)
7. [Doctors — desktop overview](#figure-07)
8. [Doctors — mobile layout](#figure-08)
9. [Doctors — interaction](#figure-09)
10. [Nurses — desktop overview](#figure-10)
11. [Nurses — mobile layout](#figure-11)
12. [Nurses — interaction](#figure-12)
13. [Wards — desktop overview](#figure-13)
14. [Wards — mobile layout](#figure-14)
15. [Wards — interaction](#figure-15)
16. [Complaints — code lookup](#figure-16)
17. [Complaints — mobile treatment lookup](#figure-17)
18. [Complaints — log treatment form](#figure-18)
19. [Reviews — desktop overview](#figure-19)
20. [Reviews — mobile layout](#figure-20)
21. [Reviews — interaction](#figure-21)
22. [Reports — consultant teams](#figure-22)
23. [Reports — mobile layout](#figure-23)
24. [Reports — staff position counts](#figure-24)

## Screenshots

Previews focus on the working area for readability. Select any preview for the complete 1440 × 900 capture.

<a id="figure-01"></a>

### Dashboard — desktop overview

<p align="left"><a href="docs/portfolio/full/01_index_1_live_v5.png"><img src="docs/portfolio/preview/01_index_1_live_v5.png" width="960" height="600" alt="Dashboard — desktop overview"></a></p>

Live dashboard page at 1440 × 900. The preview focuses on the workspace; the full image includes the whole page.

<a id="figure-02"></a>

### Dashboard — mobile layout

<p align="left"><a href="docs/portfolio/full/02_index_2_live_v5.png"><img src="docs/portfolio/preview/02_index_2_live_v5.png" width="960" height="600" alt="Dashboard — mobile layout"></a></p>

Live dashboard page at 390 × 844. The preview magnifies the top controls; the full image preserves the complete viewport.

<a id="figure-03"></a>

### Dashboard — interaction

<p align="left"><a href="docs/portfolio/full/03_index_3_live_v5.png"><img src="docs/portfolio/preview/03_index_3_live_v5.png" width="960" height="600" alt="Dashboard — interaction"></a></p>

Live dashboard page showing the dashboard lower section. The full image preserves the 1440 × 900 view.

<a id="figure-04"></a>

### Patients — desktop overview

<p align="left"><a href="docs/portfolio/full/04_patients_1_live_v5.png"><img src="docs/portfolio/preview/04_patients_1_live_v5.png" width="960" height="600" alt="Patients — desktop overview"></a></p>

Live patients page at 1440 × 900. The preview focuses on the workspace; the full image includes the whole page.

<a id="figure-05"></a>

### Patients — mobile layout

<p align="left"><a href="docs/portfolio/full/05_patients_2_live_v5.png"><img src="docs/portfolio/preview/05_patients_2_live_v5.png" width="960" height="600" alt="Patients — mobile layout"></a></p>

Live patients page at 390 × 844. The preview magnifies the top controls; the full image preserves the complete viewport.

<a id="figure-06"></a>

### Patients — interaction

<p align="left"><a href="docs/portfolio/full/06_patients_3_live_v5.png"><img src="docs/portfolio/preview/06_patients_3_live_v5.png" width="960" height="600" alt="Patients — interaction"></a></p>

Live patients page showing the new patient form. The full image preserves the 1440 × 900 view.

<a id="figure-07"></a>

### Doctors — desktop overview

<p align="left"><a href="docs/portfolio/full/07_doctors_1_live_v5.png"><img src="docs/portfolio/preview/07_doctors_1_live_v5.png" width="960" height="600" alt="Doctors — desktop overview"></a></p>

Live doctors page at 1440 × 900. The preview focuses on the workspace; the full image includes the whole page.

<a id="figure-08"></a>

### Doctors — mobile layout

<p align="left"><a href="docs/portfolio/full/08_doctors_2_live_v5.png"><img src="docs/portfolio/preview/08_doctors_2_live_v5.png" width="960" height="600" alt="Doctors — mobile layout"></a></p>

Live doctors page at 390 × 844. The preview magnifies the top controls; the full image preserves the complete viewport.

<a id="figure-09"></a>

### Doctors — interaction

<p align="left"><a href="docs/portfolio/full/09_doctors_3_live_v5.png"><img src="docs/portfolio/preview/09_doctors_3_live_v5.png" width="960" height="600" alt="Doctors — interaction"></a></p>

Live doctors page showing the new doctor form. The full image preserves the 1440 × 900 view.

<a id="figure-10"></a>

### Nurses — desktop overview

<p align="left"><a href="docs/portfolio/full/10_nurses_1_live_v5.png"><img src="docs/portfolio/preview/10_nurses_1_live_v5.png" width="960" height="600" alt="Nurses — desktop overview"></a></p>

Live nurses page at 1440 × 900. The preview focuses on the workspace; the full image includes the whole page.

<a id="figure-11"></a>

### Nurses — mobile layout

<p align="left"><a href="docs/portfolio/full/11_nurses_2_live_v5.png"><img src="docs/portfolio/preview/11_nurses_2_live_v5.png" width="960" height="600" alt="Nurses — mobile layout"></a></p>

Live nurses page at 390 × 844. The preview magnifies the top controls; the full image preserves the complete viewport.

<a id="figure-12"></a>

### Nurses — interaction

<p align="left"><a href="docs/portfolio/full/12_nurses_3_live_v5.png"><img src="docs/portfolio/preview/12_nurses_3_live_v5.png" width="960" height="600" alt="Nurses — interaction"></a></p>

Live nurses page showing the new nurse form. The full image preserves the 1440 × 900 view.

<a id="figure-13"></a>

### Wards — desktop overview

<p align="left"><a href="docs/portfolio/full/13_wards_1_live_v5.png"><img src="docs/portfolio/preview/13_wards_1_live_v5.png" width="960" height="600" alt="Wards — desktop overview"></a></p>

Live wards page at 1440 × 900. The preview focuses on the workspace; the full image includes the whole page.

<a id="figure-14"></a>

### Wards — mobile layout

<p align="left"><a href="docs/portfolio/full/14_wards_2_live_v5.png"><img src="docs/portfolio/preview/14_wards_2_live_v5.png" width="960" height="600" alt="Wards — mobile layout"></a></p>

Live wards page at 390 × 844. The preview magnifies the top controls; the full image preserves the complete viewport.

<a id="figure-15"></a>

### Wards — interaction

<p align="left"><a href="docs/portfolio/full/15_wards_3_live_v5.png"><img src="docs/portfolio/preview/15_wards_3_live_v5.png" width="960" height="600" alt="Wards — interaction"></a></p>

Live wards page showing the ward details lower section. The full image preserves the 1440 × 900 view.

<a id="figure-16"></a>

### Complaints — code lookup

<p align="left"><a href="docs/portfolio/full/16_complaints_1_live_v5.png"><img src="docs/portfolio/preview/16_complaints_1_live_v5.png" width="960" height="600" alt="Complaints — code lookup"></a></p>

Live Complaints & Treatments workspace showing complaint codes, descriptions and occurrence counts. Open the full image for the complete capture.

<a id="figure-17"></a>

### Complaints — mobile treatment lookup

<p align="left"><a href="docs/portfolio/full/17_complaints_2_live_v5.png"><img src="docs/portfolio/preview/17_complaints_2_live_v5.png" width="960" height="600" alt="Complaints — mobile treatment lookup"></a></p>

Live Complaints & Treatments workspace showing treatment codes and descriptions in a narrow layout. Open the full image for the complete capture.

<a id="figure-18"></a>

### Complaints — log treatment form

<p align="left"><a href="docs/portfolio/full/18_complaints_3_live_v5.png"><img src="docs/portfolio/preview/18_complaints_3_live_v5.png" width="960" height="600" alt="Complaints — log treatment form"></a></p>

Live Complaints & Treatments workspace showing patient, complaint, treatment, doctor and date fields. Open the full image for the complete capture.

<a id="figure-19"></a>

### Reviews — desktop overview

<p align="left"><a href="docs/portfolio/full/19_reviews_1_live_v5.png"><img src="docs/portfolio/preview/19_reviews_1_live_v5.png" width="960" height="600" alt="Reviews — desktop overview"></a></p>

Live reviews page at 1440 × 900. The preview focuses on the workspace; the full image includes the whole page.

<a id="figure-20"></a>

### Reviews — mobile layout

<p align="left"><a href="docs/portfolio/full/20_reviews_2_live_v5.png"><img src="docs/portfolio/preview/20_reviews_2_live_v5.png" width="960" height="600" alt="Reviews — mobile layout"></a></p>

Live reviews page at 390 × 844. The preview magnifies the top controls; the full image preserves the complete viewport.

<a id="figure-21"></a>

### Reviews — interaction

<p align="left"><a href="docs/portfolio/full/21_reviews_3_live_v5.png"><img src="docs/portfolio/preview/21_reviews_3_live_v5.png" width="960" height="600" alt="Reviews — interaction"></a></p>

Live reviews page showing the new review form. The full image preserves the 1440 × 900 view.

<a id="figure-22"></a>

### Reports — consultant teams

<p align="left"><a href="docs/portfolio/full/22_reports_1_live_v5.png"><img src="docs/portfolio/preview/22_reports_1_live_v5.png" width="960" height="600" alt="Reports — consultant teams"></a></p>

Live Q1 result listing consultants, team doctors, specialties and join dates. The complete page is in the full image.

<a id="figure-23"></a>

### Reports — mobile layout

<p align="left"><a href="docs/portfolio/full/23_reports_2_live_v5.png"><img src="docs/portfolio/preview/23_reports_2_live_v5.png" width="960" height="600" alt="Reports — mobile layout"></a></p>

Live reports page at 390 × 844. The preview magnifies the top controls; the full image preserves the complete viewport.

<a id="figure-24"></a>

### Reports — staff position counts

<p align="left"><a href="docs/portfolio/full/24_reports_3_live_v5.png"><img src="docs/portfolio/preview/24_reports_3_live_v5.png" width="960" height="600" alt="Reports — staff position counts"></a></p>

Live Q12 result showing staff positions and counts, distinct from the Q1 team report. The full image preserves the complete table.

<a id="author"></a>

## About the Author

Mohammad Rohaan · BS Computer Science, FAST-NUCES. This project connects database design with a practical browser interface and documents what can be reproduced from the local files.

[GitHub profile](https://github.com/rohaan2802) · [Project guide](docs/PROJECT_GUIDE.md)
