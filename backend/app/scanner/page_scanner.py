from pathlib import Path

from playwright.sync_api import sync_playwright

AXE_SCRIPT = (Path(__file__).parent / "axe.min.js").read_text(encoding="utf-8")


def scan_page(url: str) -> dict:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page()
        page.goto(url)
        page.evaluate(AXE_SCRIPT)
        result = page.evaluate("() => axe.run(document, {iframes: false})")
        title = page.title()
        browser.close()
    return {"title": title, "violations": result["violations"]}