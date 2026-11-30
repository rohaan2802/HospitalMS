"""Capture the deployed hospital site as 24 full-size browser screenshots."""
from pathlib import Path
from datetime import datetime, timezone
import json
import sys
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "docs" / "live_captures"
DEST.mkdir(parents=True, exist_ok=True)
BASE = "https://rohaan2802.alwaysdata.net/"
PAGES = ["index", "patients", "doctors", "nurses", "wards", "complaints", "reviews", "reports"]
INTERACTIONS = {
    "patients": "#addPatientBtn", "doctors": "button[onclick='openAddDoctor()']",
    "nurses": "button[onclick=\"openModal('nurseModal')\"]",
    "reviews": "button[onclick=\"openModal('reviewModal')\"]",
}
SPECIAL_STATES = {
    "complaints": ["complaint code lookup", "mobile treatment lookup", "log treatment form"],
    "reports": ["consultant teams", "mobile report controls", "staff position counts"],
}
requested = set(sys.argv[1:]) if len(sys.argv) > 1 else set(PAGES)
if not requested <= set(PAGES):
    raise ValueError(f"Unknown page: {sorted(requested - set(PAGES))}")
manifest_path = DEST / "capture_manifest.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {"source": BASE, "pages": []}
earlier_time = manifest.pop("captured_at_utc", None)
previous = {item["page"]: item for item in manifest["pages"]}
for item in previous.values():
    item.setdefault("captured_at_utc", earlier_time)

def open_live_page(page, url):
    for attempt in range(3):
        try:
            return page.goto(url, wait_until="domcontentloaded", timeout=45000)
        except PlaywrightTimeout:
            if attempt == 2:
                raise
            page.wait_for_timeout(900)

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(channel="msedge", headless=True)
    for page_name in PAGES:
        if page_name not in requested:
            continue
        page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        url = BASE + page_name + ".html"
        response = open_live_page(page, url)
        assert response and response.status == 200, (url, response.status if response else "no response")
        page.wait_for_timeout(650)
        if page_name == "complaints":
            page.wait_for_function("document.querySelector('#complaintFilter').options.length > 1", timeout=15000)
            page.locator("#tabComplaints").click(timeout=5000)
            page.locator("#complaintsTbody tr").first.wait_for(timeout=10000)
        page.screenshot(path=str(DEST / f"{page_name}_1.png"), animations="disabled")
        mobile = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1, is_mobile=True, has_touch=True)
        mobile_response = open_live_page(mobile, url)
        assert mobile_response and mobile_response.status == 200, url
        mobile.wait_for_timeout(550)
        if page_name == "complaints":
            mobile.wait_for_function("document.querySelector('#complaintFilter').options.length > 1", timeout=15000)
            mobile.locator("#tabTreatments").click(timeout=5000)
            mobile.locator("#treatmentsTbody tr").first.wait_for(timeout=10000)
        mobile.screenshot(path=str(DEST / f"{page_name}_2.png"), animations="disabled")
        mobile.close()
        if page_name == "complaints":
            page.locator("button[onclick=\"openModal('pctModal')\"]").click(timeout=5000)
            page.locator("#pctModal.open").wait_for(timeout=5000)
        elif page_name == "reports":
            page.locator("#queryNo").select_option("12")
            page.locator("#runReportBtn").click(timeout=5000)
            page.wait_for_function("document.querySelector('#reportHead')?.innerText.includes('STAFF POSITION')", timeout=10000)
        elif page_name in INTERACTIONS:
            page.locator(INTERACTIONS[page_name]).first.click(timeout=5000)
            page.wait_for_timeout(350)
        else:
            page.evaluate("window.scrollTo(0, document.documentElement.scrollHeight)")
            page.wait_for_timeout(250)
        page.screenshot(path=str(DEST / f"{page_name}_3.png"), animations="disabled")
        previous[page_name] = {"page": page_name, "url": url, "status": response.status,
                               "captured_at_utc": datetime.now(timezone.utc).isoformat(),
                               "captures": [f"{page_name}_1.png", f"{page_name}_2.png", f"{page_name}_3.png"],
                               "states": SPECIAL_STATES.get(page_name, ["desktop overview", "mobile layout", "interaction or lower page"])}
        print(f"Captured {page_name}: overview, mobile, interaction", flush=True)
        page.close()
    browser.close()

manifest["pages"] = [previous[name] for name in PAGES]
manifest["updated_at_utc"] = datetime.now(timezone.utc).isoformat()
manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
