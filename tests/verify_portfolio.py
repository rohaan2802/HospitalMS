"""Check image integrity, README parity and responsive case-study controls."""
from pathlib import Path
import json
import re
from hashlib import sha256
from urllib.parse import urlsplit
from PIL import Image, ImageChops, ImageStat
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
figures = json.loads((DOCS / "portfolio/gallery.json").read_text(encoding="utf-8"))
readme = (ROOT / "README.md").read_text(encoding="utf-8")
site = (DOCS / "index.html").read_text(encoding="utf-8")
assert len(figures) == 24
assert len({figure["full"] for figure in figures}) == 24
assert len({figure["preview"] for figure in figures}) == 24
assert len(re.findall(r"<img src=\"docs/portfolio/preview/", readme)) == 24
assert len(re.findall(r"<figure data-category=", site)) == 24
assert all(figure["source"].startswith("https://rohaan2802.alwaysdata.net/") for figure in figures)
manifest = json.loads((DOCS / "live_captures/capture_manifest.json").read_text(encoding="utf-8"))
assert len(manifest["pages"]) == 8
assert all(page["status"] == 200 for page in manifest["pages"])
originals = [DOCS / "live_captures" / name for page in manifest["pages"] for name in page["captures"]]
assert len({sha256(path.read_bytes()).hexdigest() for path in originals}) == 24
for page in manifest["pages"]:
    first, _, third = [DOCS / "live_captures" / name for name in page["captures"]]
    with Image.open(first) as before, Image.open(third) as after:
        crop = (240, 150, 1440, 850)
        before_small = before.convert("RGB").crop(crop).resize((240, 140))
        after_small = after.convert("RGB").crop(crop).resize((240, 140))
        difference = ImageStat.Stat(ImageChops.difference(before_small, after_small)).mean
        assert sum(difference) / 3 > 5.5, f"Near-duplicate evidence: {page['page']}"
for index, figure in enumerate(figures):
    for key, size in (("full", (1440, 900)), ("preview", (960, 600))):
        with Image.open(DOCS / figure[key]) as image:
            assert image.size == size, (figure[key], image.size)
            image.verify()
    assert f'docs/{figure["preview"]}' in readme
    assert figure["preview"] in site
    original_path = DOCS / "live_captures" / manifest["pages"][index // 3]["captures"][index % 3]
    with Image.open(original_path) as original, Image.open(DOCS / figure["full"]) as full:
        expected = original.convert("RGB")
        actual = full.convert("RGB") if original.size == (1440, 900) else full.crop((525, 28, 915, 872)).convert("RGB")
        assert ImageChops.difference(expected, actual).getbbox() is None, figure["full"]
link_rows = re.findall(r"^\| (Repository|GitHub Pages|Live application) \|.*$", readme, re.M)
assert link_rows == ["Repository", "GitHub Pages", "Live application"], link_rows
live_app = "https://rohaan2802.alwaysdata.net/index.html"
assert f"| Live application | [{live_app}]({live_app}) |" in readme
assert f'<a href="{live_app}">{live_app}</a>' in site
assert re.search(r'^\[!\[Live demo\].*\]\(' + re.escape(live_app) + r'\)$', readme, re.M)
assert "[Live page]" not in readme.split("## Screenshots", 1)[1]
assert "Live page</a>" not in site
assert len(re.findall(r"^### .* — .+$", readme, re.M)) == 24
assert readme.rfind("## About the Author") > readme.rfind("### ")
assert site.index('id="gallery"') < site.index('id="author"') < site.index("<footer>")
nav = re.search(r'<nav id="nav".*?</nav>', site, re.S).group()
assert re.findall(r'href="(#[^"]+)"', nav)[-2:] == ["#gallery", "#author"]
readme_anchors = set(re.findall(r'<a id="([^"]+)"', readme)) | {"figure-index", "screenshots"}
for target in re.findall(r'\]\(([^)]+)\)', readme):
    parsed = urlsplit(target)
    if parsed.scheme:
        assert parsed.scheme == "https", target
    elif target.startswith("#"):
        assert target[1:] in readme_anchors, target
    else:
        assert (ROOT / parsed.path).resolve().exists(), target
ids = set(re.findall(r'\bid="([^"]+)"', site))
for target in re.findall(r'<a\b[^>]*\bhref="([^"]+)"', site):
    parsed = urlsplit(target)
    if parsed.scheme:
        assert parsed.scheme == "https", target
    elif target.startswith("#"):
        assert target[1:] in ids, target
    else:
        assert (DOCS / parsed.path).resolve().exists(), target
icon_href = re.search(r'<link rel="icon" href="([^"]+)"', site).group(1)
assert icon_href == "favicon.svg?v=2"
assert ".." not in urlsplit(icon_href).path
for target in ("portfolio/style.css", "portfolio/main.js", urlsplit(icon_href).path):
    assert (DOCS / target).resolve().exists(), target
print("Static checks passed: 24 live captures, dimensions, parity and three links.")

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(channel="msedge", headless=True)
    url = (DOCS / "index.html").as_uri()
    for width, height in ((1440, 900), (1366, 768), (1280, 800),
                          (1024, 768), (390, 844), (320, 720)):
        page = browser.new_page(viewport={"width": width, "height": height},
                                has_touch=width <= 390, is_mobile=width <= 390)
        page.goto(url, wait_until="domcontentloaded")
        page.locator("#count").wait_for()
        assert page.locator("#count").inner_text() == "24 of 24 figures"
        overflow = page.evaluate("""() => ({width: innerWidth, scroll: document.documentElement.scrollWidth,
          nodes: [...document.querySelectorAll('*')].filter(e => e.getBoundingClientRect().right > innerWidth + 1)
            .slice(0, 8).map(e => [e.tagName, e.id, e.className, Math.round(e.getBoundingClientRect().right)])})""")
        assert overflow["scroll"] <= overflow["width"] + 1, overflow
        for theme in ("light", "dark"):
            page.evaluate("(value) => localStorage.setItem('hospital-case-theme', value)", theme)
            page.reload(wait_until="domcontentloaded")
            assert page.locator("html").get_attribute("data-theme") == theme
            assert page.locator(".gallery figure:visible").count() == 24
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (width, theme)
        page.locator("#theme").click()
        assert page.locator("html").get_attribute("data-theme") == "light"
        page.locator("#theme").click()
        assert page.locator("html").get_attribute("data-theme") == "dark"
        if width <= 1024:
            page.locator("#menu").click()
            assert page.locator("#menu").get_attribute("aria-expanded") == "true"
            page.locator('nav a[href="#architecture"]').click()
            assert page.locator("#menu").get_attribute("aria-expanded") == "false"
            assert page.locator("#architecture").is_visible()
            page.wait_for_function('document.querySelector(\'nav a[href="#architecture"]\').classList.contains("active")')
        if width <= 390:
            area = page.locator("#architecture .scroll").first
            slider = page.locator("#architecture .scroll-control input").first
            assert slider.is_visible()
            slider.evaluate("e => {e.value='1000'; e.dispatchEvent(new Event('input',{bubbles:true}))}")
            assert area.evaluate("e => e.scrollLeft > 0")
        page.locator("#search").fill("reports")
        assert page.locator("#count").inner_text() == "3 of 24 figures"
        page.locator("#search").fill("")
        page.locator("#category").select_option("patients")
        assert page.locator("#count").inner_text() == "3 of 24 figures"
        page.locator("#category").select_option("All")
        page.locator(".capture").first.click()
        assert page.locator("#viewer").is_visible()
        page.locator("#next").click()
        assert "mobile layout" in page.locator("#viewer-title").inner_text()
        page.locator("#zoom").click()
        assert page.locator("#zoom").get_attribute("aria-pressed") == "true"
        if width <= 390:
            assert page.locator(".image-wrap").evaluate("e => e.scrollWidth > e.clientWidth")
        page.keyboard.press("ArrowRight")
        assert "interaction" in page.locator("#viewer-title").inner_text()
        page.locator("#previous").click()
        assert "mobile layout" in page.locator("#viewer-title").inner_text()
        if width <= 390:
            page.evaluate("""() => {const e=document.querySelector('#viewer-image');
              const touch=x=>new Touch({identifier:1,target:e,clientX:x,clientY:100});
              e.dispatchEvent(new TouchEvent('touchstart',{bubbles:true,changedTouches:[touch(230)]}));
              e.dispatchEvent(new TouchEvent('touchend',{bubbles:true,changedTouches:[touch(60)]}));}""")
            assert "interaction" in page.locator("#viewer-title").inner_text()
        page.locator("#close").click()
        assert not page.locator("#viewer").is_visible()
        if width <= 1320:
            page.locator("#menu").click()
        page.locator('nav a[href="#author"]').click()
        page.wait_for_function('document.querySelector(\'nav a[href="#author"]\').classList.contains("active")')
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        assert page.locator("#back-top").is_visible()
        page.locator("#back-top").click()
        page.wait_for_function("window.scrollY < 100")
        page.close()
        print(f"Browser checks passed: {width} × {height}, light and dark.")
    browser.close()
