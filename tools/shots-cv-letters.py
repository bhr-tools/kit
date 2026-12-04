"""CV letters: the application's Letter tab, the General CV's Letter tab, the bank (desktop and phone, light/dark)."""
import os, sys
from playwright.sync_api import sync_playwright, expect
BASE, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
errors = []

def snap(page, name, wait=1500):
    page.wait_for_timeout(wait)
    page.screenshot(path=f"{OUT}/{name}.png")

def run(b, scheme, vp, tag, first):
    ctx = b.new_context(viewport=vp, color_scheme=scheme)
    page = ctx.new_page()
    page.on("console", lambda m: m.type == "error" and errors.append(m.text))
    page.on("pageerror", lambda e: errors.append(str(e)))
    n = f"{tag}-{scheme}"
    page.goto(BASE + "/#/apps"); expect(page.locator(".apps-row[data-id]").first).to_be_visible()
    page.locator(".apps-row", has_text="Acme").click()
    if first:
        page.locator("button", has_text="Create the CV").click()
        snap(page, f"{n}-create", 500)
        page.locator(".modal .btn-primary").click()
        page.wait_for_timeout(800)
    page.locator(".tabs .tab", has_text="Letter").click()
    snap(page, f"{n}-app-letter", 2000)
    page.goto(BASE + "/#/general")
    page.locator(".tabs .tab", has_text="Letter").click()
    snap(page, f"{n}-general-letter", 2000)
    page.goto(BASE + "/#/bank"); snap(page, f"{n}-bank", 800)
    ctx.close()

with sync_playwright() as p:
    b = p.chromium.launch()
    first = True
    for vp, tag in (({"width": 1600, "height": 900}, "desk"), ({"width": 390, "height": 844}, "phone")):
        for scheme in ("light", "dark"):
            try:
                run(b, scheme, vp, tag, first); first = False
            except Exception as e:
                print(f"{tag} {scheme}: {e}".splitlines()[0])
    b.close()
print("JS errors:", errors or "none")
