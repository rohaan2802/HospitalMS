"""Build the public case study and a gallery from repository-owned evidence."""
from pathlib import Path
import html
import json
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "portfolio"
FULL = OUT / "full"
PREVIEW = OUT / "preview"
for folder in (FULL, PREVIEW):
    folder.mkdir(parents=True, exist_ok=True)

LIVE_PAGES = [("Dashboard", "index"), ("Patients", "patients"), ("Doctors", "doctors"),
              ("Nurses", "nurses"), ("Wards", "wards"), ("Complaints", "complaints"),
              ("Reviews", "reviews"), ("Reports", "reports")]
LIVE_VIEWS = ("desktop overview", "mobile layout", "interaction")
VIEW_LABELS = {
    "complaints": ("code lookup", "mobile treatment lookup", "log treatment form"),
    "reports": ("consultant teams", "mobile layout", "staff position counts"),
}
INTERACTION_DETAIL = {
    "index": "dashboard lower section",
    "patients": "new patient form",
    "doctors": "new doctor form",
    "nurses": "new nurse form",
    "wards": "ward details lower section",
    "reviews": "new review form",
}

def capture_caption(title, page, view):
    if page == "complaints":
        detail = {"code lookup": "complaint codes, descriptions and occurrence counts",
                  "mobile treatment lookup": "treatment codes and descriptions in a narrow layout",
                  "log treatment form": "patient, complaint, treatment, doctor and date fields"}[view]
        return f"Live Complaints & Treatments workspace showing {detail}. Open the full image for the complete capture."
    if page == "reports" and view == "consultant teams":
        return "Live Q1 result listing consultants, team doctors, specialties and join dates. The complete page is in the full image."
    if page == "reports" and view == "staff position counts":
        return "Live Q12 result showing staff positions and counts, distinct from the Q1 team report. The full image preserves the complete table."
    if view == "mobile layout":
        return f"Live {title.lower()} page at 390 × 844. The preview magnifies the top controls; the full image preserves the complete viewport."
    if view == "interaction":
        return f"Live {title.lower()} page showing the {INTERACTION_DETAIL[page]}. The full image preserves the 1440 × 900 view."
    return f"Live {title.lower()} page at 1440 × 900. The preview focuses on the workspace; the full image includes the whole page."

EVIDENCE = [(f"{title} — {view}", f"https://rohaan2802.alwaysdata.net/{page}.html", title.lower(),
             capture_caption(title, page, view))
            for title, page in LIVE_PAGES for view in VIEW_LABELS.get(page, LIVE_VIEWS)]

figures = []
for number, (title, source, category, caption) in enumerate(EVIDENCE, 1):
    page_name = LIVE_PAGES[(number - 1) // 3][1]
    view_number = (number - 1) % 3 + 1
    name = f"{number:02d}_{page_name}_{view_number}_live_v5.png"
    figure = {"title": title, "source": source, "category": category, "caption": caption,
              "full": f"portfolio/full/{name}", "preview": f"portfolio/preview/{name}"}
    capture = ROOT / "docs" / "live_captures" / f"{page_name}_{view_number}.png"
    with Image.open(capture) as original:
        if original.size == (1440, 900):
            frame = original.convert("RGB")
        else:
            assert original.size == (390, 844), capture
            frame = Image.new("RGB", (1440, 900), "#cbdce5")
            frame.paste(original.convert("RGB"), ((1440 - original.width) // 2,
                                                   (900 - original.height) // 2))
        frame.save(ROOT / "docs" / figure["full"], optimize=True)
        if view_number == 2:
            focus = original.convert("RGB").crop((0, 0, 390, 520)).resize(
                (450, 600), Image.Resampling.LANCZOS)
            preview = Image.new("RGB", (960, 600), "#cbdce5")
            preview.paste(focus, (255, 0))
        elif view_number == 3 and page_name in {"patients", "doctors", "nurses", "reviews", "complaints"}:
            preview = frame.crop((240, 120, 1200, 720))
        elif view_number == 3 and page_name == "reports":
            preview = frame.crop((240, 0, 1440, 750)).resize(
                (960, 600), Image.Resampling.LANCZOS)
        elif view_number == 3:
            preview = frame.crop((240, 150, 1440, 900)).resize(
                (960, 600), Image.Resampling.LANCZOS)
        else:
            preview = frame.crop((240, 0, 1440, 750)).resize(
                (960, 600), Image.Resampling.LANCZOS)
        preview.save(ROOT / "docs" / figure["preview"], optimize=True)
    figures.append(figure)

(OUT / "gallery.json").write_text(json.dumps(figures, indent=2) + "\n", encoding="utf-8")
repository = "https://github.com/rohaan2802/Hospital_MS"
pages = "https://rohaan2802.github.io/Hospital_MS/"
resource = "https://rohaan2802.alwaysdata.net/index.html"
sections = [
    ("overview", "Overview", "Ivor Paine Memorial Hospital is a database lab project presented as a responsive hospital operations app. The application accepts form input for patient admissions, staff records, complaints, treatments and reviews. Its maintained path contains eight operational pages, a PHP API, and a seeded MySQL model with 14 tables. The Reports workspace exposes 12 read-only queries; the case study records 24 captures from the deployed application."),
    ("inside", "What’s Inside", "The root HTML, CSS and JavaScript files make up the browser application. The api/ endpoints and config/db.php supply JSON responses through PDO. The sql/mysql_schema.sql file creates and seeds the current MySQL model. The docs/ folder contains entity notes, archived coursework, a recruiter guide, capture provenance and this static case study. The PHP app and the static case study serve different purposes and have different runtime requirements."),
    ("architecture", "Project Breakdown", "Page controllers call relative JSON endpoints through js/api.js. PHP endpoints connect through config/db.php and use PDO prepared statements for database operations. Read-only sample responses allow a static preview when PHP is absent, with a visible sample-data notice. Failed POST, PUT and DELETE calls report errors instead of success. The current MySQL report logic lives in api/reports.php; the archived SQL Server style query file is reference material."),
    ("model", "Data Model", "The schema groups 14 tables into clinical areas, staff subtypes, capacity, patient care and performance history. Foreign keys connect wards to specialties, staff to doctor and nurse roles, doctors to consultant teams, patients to beds and care units, and treatments to complaints. A unique bed assignment and date checks express important rules. The bundled INSERT statements are educational sample data, not production patient records."),
    ("setup", "Setup", "Install PHP 8 with PDO MySQL and MySQL 8. Create an empty hospitaldb database, import sql/mysql_schema.sql, then set DB_HOST, DB_PORT, DB_NAME, DB_USER and DB_PASSWORD in the PowerShell session. The .env.example file is a reference; the app does not load it automatically. Run ./run.ps1 and open http://localhost:8000 for the PHP application. The separate static case study is docs/index.html and can be opened directly or served from GitHub Pages."),
    ("demo", "Demo Walkthrough", "The demo begins with occupancy and staffing on Dashboard, moves to the admission form and assignment controls on Patients, then compares staff and care workflows. It ends with two distinct Reports outputs: Q1 consultant teams and Q12 staff position counts. The walkthrough below states the action and observable result for each step. If PHP is unavailable locally, the app labels sample data and refuses writes."),
    ("results", "Saved Results and Verification", "The repository contains 24 distinct browser captures from the deployed Alwaysdata application: desktop, mobile and workflow states for all eight pages. The Complaints captures show a code lookup, a mobile treatment lookup and a treatment form. The Reports captures show Q1 consultant teams and Q12 staff counts. Each live page returned HTTP 200 during capture. Full images preserve the source pixels; focused previews, titles and order match in the README and case study."),
    ("limits", "Limitations", "GitHub Pages serves only the case study; it cannot run PHP or MySQL. The application has a disabled auth endpoint and a no-op requireAuth(), so deploy only for a controlled demo until authentication and access controls are implemented. Browser fallback GET data is illustrative and is not a database snapshot. The original report_queries.sql uses SQL Server GO syntax and is not the active MySQL import."),
    ("author", "About the Author", "Mohammad Rohaan · BS Computer Science, FAST-NUCES. This project connects database design with a practical browser interface and documents what can be reproduced from the local files."),
]
public_sections = [section for section in sections if section[0] != "author"]
author_description = next(prose for key, _, prose in sections if key == "author")
workspaces = [
    ("Dashboard", "index.html", "dashboard.php", "Occupancy, staffing and recent admissions"),
    ("Patients", "patients.html", "patients.php", "Admissions, assignments and records"),
    ("Doctors", "doctors.html", "doctors.php", "Team membership and consultant links"),
    ("Nurses", "nurses.html", "nurses.php", "Ward and care-unit assignments"),
    ("Wards", "wards.html", "wards.php", "Beds and ward capacity"),
    ("Complaints", "complaints.html", "complaints.php", "Complaints and treatments"),
    ("Reviews", "reviews.html", "reviews.php", "Doctor performance history"),
    ("Reports", "reports.html", "reports.php", "Twelve read-only report queries"),
]
report_names = [
    "Consultants and their team doctors",
    "Wards with sisters, care units and in-charge nurses",
    "Patients with complaints and treatments",
    "Junior houseman, patients and care-unit nurse",
    "Consultants with unique specialty",
    "Complaint, treatment and doctor experience",
    "Patients with more than one complaint",
    "Patients grouped by treatment within complaint",
    "Performance history for doctor",
    "Full medical details for patient",
    "Treatments for complaint between dates",
    "Staff positions and count",
]
model_groups = [
    ("Clinical areas", "specialty, ward", "Specialty and ward ownership"),
    ("People", "staff, doctor, consultant, nurse", "Staff identities and role-specific records"),
    ("Capacity", "care_unit, bed", "Ward placement and bed availability"),
    ("Patient care", "patient, complaint, treatment, patient_complaint_treatment", "Admission and treatment timeline"),
    ("Performance", "doctor_experience, performance_review", "Experience and periodic reviews"),
]
demo_steps = [
    ("1", "Dashboard", "Inspect occupancy, staffing and recent activity"),
    ("2", "Patients", "Open the admission form and inspect ward, bed and doctor controls"),
    ("3", "Doctors and Nurses", "Compare team membership and ward assignments"),
    ("4", "Complaints and Reviews", "Inspect treatment and performance workflows"),
    ("5", "Reports", "Compare Q1 consultant/team rows with Q12 staff position counts"),
]
request_methods = [
    ("GET", "Lists, lookup metadata and reports", "Read-only sample data is labelled when the API cannot be reached"),
    ("POST", "Create patients, staff, treatments and reviews", "A failed request raises an error; no false success is shown"),
    ("PUT", "Update supported patient, staff and review records", "The endpoint returns JSON after the database operation"),
    ("DELETE", "Remove supported records", "The endpoint handles related rows where the implementation requires it"),
]
schema_rules = [
    ("Unique specialty name", "specialty.specialty_name", "Prevents duplicate specialty labels"),
    ("Ward ownership", "ward.specialty_id", "References the specialty table"),
    ("Patient bed assignment", "patient.bed_no", "Unique and references an existing bed"),
    ("Date order", "patient and treatment dates", "Discharge or end dates cannot precede start dates"),
    ("Role categories", "doctor.position and nurse.nurse_type", "CHECK constraints restrict supported values"),
]
report_inputs = [
    ("Q1–Q8 and Q12", "Query number", "No additional filter is required"),
    ("Q9", "Doctor number", "Performance history for one doctor"),
    ("Q10", "Patient number", "Medical details for one patient"),
    ("Q11", "Complaint code and date range", "Treatments started during the selected period"),
]
saved_outputs = [
    ("Raw browser evidence", "docs/live_captures/", "24 original captures and an HTTP-status manifest"),
    ("Recruiter figures", "docs/portfolio/full/ and preview/", "24 complete 1440 × 900 images and 24 focused 960 × 600 previews"),
    ("Static case study", "docs/index.html", "Responsive page with searchable gallery and source links"),
    ("Verification record", "docs/verification.md", "Checks, results and stated limits of local verification"),
]
project_limits = [
    ("Authentication", "The current requireAuth() path does not enforce access", "Use only as a controlled educational demo"),
    ("Static hosting", "GitHub Pages cannot execute PHP or MySQL", "Serve the application on a PHP/MySQL host"),
    ("Read fallback", "GET sample rows are illustrative", "Check the sample-data notice before treating rows as live"),
    ("Archived SQL", "Older report_queries.sql uses SQL Server GO batches", "Import the maintained MySQL schema and use api/reports.php"),
]

def markdown_table(headers, rows):
    head = "| " + " | ".join(headers) + " |\n"
    divider = "| " + " | ".join("---" for _ in headers) + " |\n"
    body = "".join("| " + " | ".join(map(str, row)) + " |\n" for row in rows)
    return head + divider + body + "\n"

def html_table(headers, rows):
    head = "".join(f"<th>{html.escape(value)}</th>" for value in headers)
    body = "".join("<tr>" + "".join(f"<td>{html.escape(str(value))}</td>" for value in row) + "</tr>" for row in rows)
    return f'<div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'

setup_code = "mysql -u YOUR_USER -p -e 'CREATE DATABASE hospitaldb CHARACTER SET utf8mb4'\nmysql -u YOUR_USER -p hospitaldb -e 'source sql/mysql_schema.sql'\n$env:DB_NAME = 'hospitaldb'\n$env:DB_USER = 'YOUR_USER'\n$env:DB_PASSWORD = 'YOUR_PASSWORD'\n./run.ps1"
badges = [
    ("PHP", "PHP-API", "php", "../api/patients.php"),
    ("MySQL", "MySQL-Seeded_schema", "mysql", "../sql/mysql_schema.sql"),
    ("PDO", "PDO-Prepared_queries", "php", "../config/db.php"),
    ("JavaScript", "JavaScript-Frontend", "javascript", "../js/api.js"),
    ("Pages", "Pages-Case_study", "githubpages", pages),
    ("Source", "GitHub-Repository", "github", repository),
    ("Figures", "Figures-24", "image", "#gallery"),
    ("Live demo", "Live-Application", "googlechrome", resource),
    ("ER diagram", "ER-Editable_diagram", "diagramsdotnet", "../docs/archive/entity_relationship_diagram.drawio"),
    ("Captures", "Captures-24_live", "googlechrome", "../docs/live_captures/capture_manifest.json"),
    ("Reports", "Reports-12_queries", "chartdotjs", "../api/reports.php"),
    ("Verified", "Checks-Verified", "githubactions", "../docs/verification.md"),
    ("Workspace", "VS_Code-Workspace", "visualstudiocode", "../Hospital_MS.code-workspace"),
]
badge_url = lambda value, logo: f"https://img.shields.io/badge/{value}-176c66?logo={logo}&logoColor=white"
readme = '<div align="center">\n\n# Hospital_MS\n\n**Hospital operations interface, PHP API and relational MySQL model.**\n\n'
readme += "\n".join(f'[![{label}]({badge_url(value, logo)})]({"#screenshots" if target == "#gallery" else target.replace("../", "")})' for label, value, logo, target in badges)
readme += "\n\n</div>\n\n## Live Links\n\n| What | Link |\n| --- | --- |\n"
readme += f"| Repository | [{repository}]({repository}) |\n| GitHub Pages | [{pages}]({pages}) |\n| Live application | [{resource}]({resource}) |\n\n"
readme += "## Contents\n\n" + "\n".join(f"{i}. [{title}](#{key})" for i, (key, title, _) in enumerate(public_sections, 1)) + "\n"
readme += "9. [Figure Index](#figure-index)\n10. [Screenshots](#screenshots)\n11. [About the Author](#author)\n\n"
for key, title, prose in public_sections:
    readme += f"<a id=\"{key}\"></a>\n\n## {title}\n\n{prose}\n\n"
    if key == "overview":
        readme += "| Measure | Saved project evidence |\n| --- | --- |\n| Operational pages | 8 browser workspaces |\n| Database tables | 14 in the maintained MySQL schema |\n| Report queries | 12 in the current PHP endpoint |\n| Live captures | 24 across desktop, mobile and interaction states |\n\n"
    if key == "inside":
        readme += "| Folder or file | Purpose |\n| --- | --- |\n| `api/`, `config/` | PHP endpoints and database connection |\n| `css/`, `js/`, root HTML | Browser application |\n| `sql/` | Maintained MySQL schema and reference queries |\n| `docs/` | Case study, live captures, model notes and archive |\n| `tools/` | Capture and case-study build scripts |\n| `tests/` | Browser and API regression checks |\n| [`Hospital_MS.code-workspace`](Hospital_MS.code-workspace) | VS Code project and runnable tasks |\n| `run.ps1` | Local PHP launcher |\n| `requirements-portfolio.txt` | Tested Python dependencies |\n\n[Project guide](docs/PROJECT_GUIDE.md) · [Maintained API helper](js/api.js) · [Case-study source](tools/generate_portfolio.py)\n\n"
    if key == "architecture":
        readme += "| Workspace | Browser page | PHP endpoint | Main task |\n| --- | --- | --- | --- |\n"
        readme += "".join(f"| {name} | [`{page}`]({page}) | [`api/{endpoint}`](api/{endpoint}) | {purpose} |\n" for name, page, endpoint, purpose in workspaces) + "\n"
        readme += "### Request flow\n\n1. A browser page collects input and calls `js/api.js`.\n2. A PHP endpoint validates the request and uses `config/db.php` to connect through PDO.\n3. MySQL returns rows; PHP sends JSON; the page controller renders the result or an error.\n\n"
        readme += "### API request behavior\n\n" + markdown_table(("Method", "Used for", "Observed contract"), request_methods)
    if key == "model":
        readme += "| Group | Tables | Role |\n| --- | --- | --- |\n"
        readme += "".join(f"| {group} | `{tables}` | {purpose} |\n" for group, tables, purpose in model_groups) + "\n"
        readme += "### Key constraints\n\n" + markdown_table(("Rule", "Schema area", "Effect"), schema_rules)
        readme += "[Entity mapping](docs/ENTITY_MAPPING.md) · [Table descriptions](docs/TABLE_DESCRIPTIONS.md) · [Editable ER diagram](docs/archive/entity_relationship_diagram.drawio)\n\n"
    if key == "setup":
        readme += "```powershell\n" + setup_code + "\n```\n\nFor the case-study builder and browser checks, install the pinned dependencies with `python -m pip install -r requirements-portfolio.txt`. The browser check uses Microsoft Edge; then run `python tools/generate_portfolio.py` and `python tests/verify_portfolio.py`.\n\n"
    if key == "demo":
        readme += "| Step | Workspace | Observable result |\n| --- | --- | --- |\n"
        readme += "".join(f"| {number} | {place} | {result} |\n" for number, place, result in demo_steps) + "\n"
    if key == "results":
        readme += "[Verification details](docs/verification.md) · [Capture manifest](docs/live_captures/capture_manifest.json) · [Live capture script](tools/capture_live.py)\n\n"
        readme += "The Reports screen exposes these 12 queries through `api/reports.php`:\n\n| Query | Result |\n| --- | --- |\n"
        readme += "".join(f"| Q{index} | {name} |\n" for index, name in enumerate(report_names, 1)) + "\n"
        readme += "### Report inputs\n\n" + markdown_table(("Queries", "Input", "Purpose"), report_inputs)
        readme += "### Saved outputs\n\n" + markdown_table(("Artifact", "Location", "What it contains"), saved_outputs)
    if key == "limits":
        readme += "### Deployment boundaries\n\n" + markdown_table(("Area", "Current behavior", "Practical implication"), project_limits)
readme += "## Figure Index\n\n" + "\n".join(f"{index}. [{item['title']}](#figure-{index:02d})" for index, item in enumerate(figures, 1)) + "\n\n## Screenshots\n\nPreviews focus on the working area for readability. Select any preview for the complete 1440 × 900 capture.\n\n"
for index, item in enumerate(figures, 1):
    readme += f"<a id=\"figure-{index:02d}\"></a>\n\n### {item['title']}\n\n<p align=\"left\"><a href=\"docs/{item['full']}\"><img src=\"docs/{item['preview']}\" width=\"960\" height=\"600\" alt=\"{item['title']}\"></a></p>\n\n{item['caption']}\n\n"
readme += f'<a id="author"></a>\n\n## About the Author\n\n{author_description}\n\n[GitHub profile](https://github.com/rohaan2802) · [Project guide](docs/PROJECT_GUIDE.md)\n'
(ROOT / "README.md").write_text(readme.rstrip() + "\n", encoding="utf-8", newline="\n")

nav_labels = {"overview": "Overview", "inside": "Features", "architecture": "Architecture",
              "model": "Data", "setup": "Setup", "demo": "Demo", "results": "Results",
              "limits": "Limits"}
nav = '<a href="#top">Home</a><a href="#links">Links</a><a href="#contents">Contents</a>'
nav += "".join(f'<a href="#{key}">{html.escape(nav_labels[key])}</a>' for key, _, _ in public_sections)
nav += '<a href="#gallery">Figures</a><a href="#author">Author</a>'
view_icon = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/></svg>'
cards = "".join(f'<figure data-category="{item["category"]}"><button class="capture" type="button" data-index="{index}" aria-label="Open full image of {html.escape(item["title"])}"><img src="{item["preview"]}" width="960" height="600" loading="lazy" alt="{html.escape(item["title"])}"><span class="capture-action" aria-hidden="true">{view_icon} View full size</span></button><h3>{html.escape(item["title"])}</h3><figcaption>{html.escape(item["caption"])}</figcaption></figure>' for index, item in enumerate(figures))
site = (ROOT / "tools" / "templates" / "case_study.html").read_text(encoding="utf-8")
html_sections = ""
for key, title, prose in public_sections:
    body = f"<p>{html.escape(prose)}</p>"
    if key == "overview":
        body += '<div class="stat-grid"><div><strong>8</strong><span>Workspaces</span></div><div><strong>14</strong><span>MySQL tables</span></div><div><strong>12</strong><span>Report queries</span></div><div><strong>24</strong><span>Live captures</span></div></div>'
    if key == "setup": body += "<pre>" + html.escape(setup_code) + "</pre><p>For the case-study builder and browser checks, install <a href=\"../requirements-portfolio.txt\">the tested Python dependencies</a>. The browser check uses Microsoft Edge. Run <code>python tools/generate_portfolio.py</code> to rebuild the gallery.</p>"
    if key == "inside": body += '<p><a href="PROJECT_GUIDE.md">Project guide</a> · <a href="../Hospital_MS.code-workspace">VS Code workspace</a> · <a href="../js/api.js">API helper</a> · <a href="../tools/generate_portfolio.py">Case-study builder</a> · <a href="../sql/mysql_schema.sql">Schema</a> · <a href="archive/README.md">Archive index</a></p>'
    if key == "architecture":
        body += '<div class="scroll"><table><thead><tr><th>Workspace</th><th>Browser page</th><th>PHP endpoint</th><th>Main task</th></tr></thead><tbody>'
        body += "".join(f'<tr><td>{html.escape(name)}</td><td><a href="../{page}">{page}</a></td><td><a href="../api/{endpoint}">{endpoint}</a></td><td>{html.escape(purpose)}</td></tr>' for name, page, endpoint, purpose in workspaces)
        body += '</tbody></table></div>'
        body += '<h3>Request flow</h3><ol><li>Browser page collects input and calls <code>js/api.js</code>.</li><li>PHP endpoint validates the request and connects through <code>config/db.php</code>.</li><li>MySQL rows return as JSON; the page controller renders data or an error.</li></ol>'
        body += '<h3>API request behavior</h3>' + html_table(("Method", "Used for", "Observed contract"), request_methods)
    if key == "model":
        body += '<div class="scroll"><table><thead><tr><th>Group</th><th>Tables</th><th>Role</th></tr></thead><tbody>'
        body += "".join(f'<tr><td>{html.escape(group)}</td><td><code>{html.escape(tables)}</code></td><td>{html.escape(purpose)}</td></tr>' for group, tables, purpose in model_groups)
        body += '</tbody></table></div><h3>Key constraints</h3>' + html_table(("Rule", "Schema area", "Effect"), schema_rules)
        body += '<p><a href="ENTITY_MAPPING.md">Entity mapping</a> · <a href="TABLE_DESCRIPTIONS.md">Table descriptions</a> · <a href="archive/entity_relationship_diagram.drawio">Editable ER diagram</a></p>'
    if key == "demo":
        body += '<div class="scroll"><table><thead><tr><th>Step</th><th>Workspace</th><th>Observable result</th></tr></thead><tbody>'
        body += "".join(f'<tr><td>{number}</td><td>{html.escape(place)}</td><td>{html.escape(result)}</td></tr>' for number, place, result in demo_steps)
        body += '</tbody></table></div>'
    if key == "results": body += '<p><a href="verification.md">Verification details</a> · <a href="live_captures/capture_manifest.json">Capture manifest</a> · <a href="../tools/capture_live.py">Capture script</a></p>'
    if key == "results":
        body += '<h3>Report queries</h3><div class="scroll"><table><thead><tr><th>Query</th><th>Result</th></tr></thead><tbody>'
        body += "".join(f'<tr><td>Q{index}</td><td>{html.escape(name)}</td></tr>' for index, name in enumerate(report_names, 1))
        body += '</tbody></table></div><h3>Report inputs</h3>' + html_table(("Queries", "Input", "Purpose"), report_inputs)
        body += '<h3>Saved outputs</h3>' + html_table(("Artifact", "Location", "What it contains"), saved_outputs)
    if key == "limits":
        body += '<h3>Deployment boundaries</h3>' + html_table(("Area", "Current behavior", "Practical implication"), project_limits)
    html_sections += f'<section id="{key}"><h2>{html.escape(title)}</h2>{body}</section>'
author_html = f'<section id="author"><h2>About the Author</h2><p>{html.escape(author_description)}</p><p><a href="https://github.com/rohaan2802">GitHub profile</a> · <a href="PROJECT_GUIDE.md">Project guide</a></p></section>'
for old, new in {"@@NAV@@": nav, "@@CARDS@@": cards, "@@SECTIONS@@": html_sections,
                 "@@AUTHOR@@": author_html,
                 "@@CONTENTS@@": "".join(f'<li><a href="#{key}">{html.escape(title)}</a></li>' for key, title, _ in public_sections) + '<li><a href="#gallery">Evidence Gallery</a></li><li><a href="#author">About the Author</a></li>',
                 "@@REPO@@": repository, "@@PAGES@@": pages, "@@RESOURCE@@": resource,
                 "@@BADGES@@": "".join(f'<a href="{target}"><img src="{badge_url(value, logo)}" alt="{label}"></a>' for label, value, logo, target in badges),
                 "@@FIGURES@@": json.dumps(figures)}.items():
    site = site.replace(old, new)
site = site.replace("><", ">\n<")
(ROOT / "docs" / "index.html").write_text(site + "\n", encoding="utf-8", newline="\n")
print("Generated 24 full evidence figures and 24 previews.")
