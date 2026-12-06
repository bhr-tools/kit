"""CV (seeded with tests/e2e/seed.json, -no-auth): screenshot each view, desktop x light/dark."""
import os, sys
from playwright.sync_api import sync_playwright, expect
BASE, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
errors = []


def snap(page, name, wait=600):
    page.wait_for_timeout(wait)
    page.screenshot(path=f"{OUT}/{name}.png")


def esc(page):
    page.keyboard.press("Escape"); page.wait_for_timeout(250)


def desktop(b, scheme):
    ctx = b.new_context(viewport={"width": 1600, "height": 900}, color_scheme=scheme)
    page = ctx.new_page()
    page.on("console", lambda m: m.type == "error" and errors.append(m.text))
    page.on("pageerror", lambda e: errors.append(str(e)))
    n = f"desk-{scheme}"
    page.goto(BASE + "/#/apps"); expect(page.locator(".apps-row[data-id]").first).to_be_visible()
    snap(page, f"{n}-apps")
    page.locator(".type-chips .chip").first.click(button="right"); snap(page, f"{n}-menu", 300); esc(page)
    page.keyboard.press("?"); snap(page, f"{n}-help", 400); esc(page)
    page.keyboard.press("a"); snap(page, f"{n}-new-app", 400); esc(page)
    page.locator(".apps-row[data-id]").first.click(); snap(page, f"{n}-app", 1500)
    if page.locator(".date-button").count():
        page.locator(".date-button").first.click(); snap(page, f"{n}-deadline", 400); esc(page)
    page.goto(BASE + "/#/general"); snap(page, f"{n}-general", 2000)
    page.locator(".row-item").first.click(); snap(page, f"{n}-block", 800); esc(page)
    page.goto(BASE + "/#/bank"); snap(page, f"{n}-bank", 800)
    page.locator(".brow").first.click(); snap(page, f"{n}-bank-item", 600); esc(page)
    page.goto(BASE + "/#/versions"); snap(page, f"{n}-versions", 800)
    page.goto(BASE + "/#/layout"); snap(page, f"{n}-layout", 1500)
    page.goto(BASE + "/#/linkedin"); snap(page, f"{n}-linkedin", 800)
    ctx.close()


with sync_playwright() as p:
    b = p.chromium.launch()
    for scheme in ("light", "dark"):
        try:
            desktop(b, scheme)
        except Exception as e:
            print(f"{scheme}: {e}".splitlines()[0])
    b.close()
print("JS errors:", errors or "none")
