"""Collects Infosys leadership and subsidiary pages with a real browser.
The official site returns 403 to plain requests, so Playwright is used."""
import csv, datetime, re
from playwright.sync_api import sync_playwright

PAGES = {
    "Board of Directors": "https://www.infosys.com/about/management-profiles.html",
    "Executive Committee": "https://www.infosys.com/about/management-profiles/executive-committee.html",
    "Founders": "https://www.infosys.com/about/management-profiles/founders.html",
    "Subsidiaries": "https://www.infosys.com/about/subsidiaries.html",
}
HEADLESS = False          # a browser window will open briefly; that is expected
SCRAPE_DATE = datetime.date.today().isoformat()
LIST_PAGES = ("management-profiles.html", "executive-committee.html", "founders.html")

rows = []
with sync_playwright() as p:
    browser = p.chromium.launch(headless=HEADLESS)
    page = browser.new_page()
    for section, url in PAGES.items():
        resp = page.goto(url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(4000)
        text = page.inner_text("body")
        raw_name = "raw_" + re.sub(r"\W+", "_", section.lower()) + ".txt"
        with open(raw_name, "w", encoding="utf-8") as f:
            f.write(text)
        links = page.eval_on_selector_all(
            "a[href]",
            "els => els.map(e => ({href: e.href, text: e.innerText.trim(),"
            " alt: (e.querySelector('img') || {}).alt || ''}))")
        keep = [l for l in links
                if "/about/management-profiles/" in l["href"]
                and l["href"].endswith(".html")
                and not l["href"].endswith(LIST_PAGES)]
        for l in keep:
            rows.append({"Section": section, "Link_Text": l["text"],
                         "Image_Alt": l["alt"], "Href": l["href"],
                         "Scrape_Date": SCRAPE_DATE})
        print(f"{section:20} status={resp.status if resp else None} "
              f"chars={len(text)} profile_links={len(keep)}")
        print("   preview:", text[:80].replace("\n", " "))
    browser.close()

with open("Infosys_Leadership_Links_Raw.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=["Section", "Link_Text", "Image_Alt", "Href", "Scrape_Date"])
    w.writeheader()
    w.writerows(rows)
print("Saved", len(rows), "rows to Infosys_Leadership_Links_Raw.csv")
