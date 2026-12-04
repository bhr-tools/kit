"""Seed templates applied to dates, then screenshot Settings → Hours."""
import os, sys, json, datetime
from playwright.sync_api import sync_playwright
BASE, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
today = datetime.date.today()
d = lambda n: (today + datetime.timedelta(days=n)).isoformat()
TPL = [{"name": "Term", "weekly": [3, 3, 3, 3, 3, 5, 5]}, {"name": "Exams", "weekly": [6, 6, 6, 6, 6, 6, 4]}, {"name": "Holidays", "weekly": [2, 2, 2, 2, 2, 0, 0]}]
APPLY = [("Exams", d(20), d(40)), ("Holidays", d(41), d(55)), ("Term", d(56), d(120))]

def api(page, method, path, body=None):
    return page.evaluate("""async ([m, p, b]) => { const r = await fetch('/api' + p, {method: m, headers: {'Content-Type': 'application/json'}, body: b === null ? undefined : JSON.stringify(b)}); return [r.status, await r.text()]; }""", [method, path, body])

def seed(page):
    page.goto(BASE); page.wait_for_timeout(800)
    api(page, "PUT", "/availability", {"weekly": [4, 4, 4, 4, 4, 2, 0]})
    s, _ = api(page, "PUT", "/templates", {"templates": TPL, "rename": {}})
    new = s == 200
    if not new:
        api(page, "PUT", "/templates", TPL)
    for t, a, b in APPLY:
        print(api(page, "POST", "/periods" if new else "/templates/apply", {"template": t, "name": t, "from": a, "to": b}))
    api(page, "PUT", f"/days/{d(25)}", {"hours": 1})
    return new

def shoot(browser, name, vp, scheme, mobile, new):
    ctx = browser.new_context(viewport=vp, color_scheme=scheme, is_mobile=mobile, has_touch=mobile, device_scale_factor=2 if mobile else 1)
    page = ctx.new_page(); page.goto(BASE + "/#settings"); page.wait_for_timeout(1200)
    page.screenshot(path=f"{OUT}/{name}-hours.png", full_page=True)
    if new and not mobile:
        days = page.locator(".cal-day")
        a, b = days.nth(70).bounding_box(), days.nth(80).bounding_box()
        page.mouse.move(a["x"] + 5, a["y"] + 5); page.mouse.down()
        page.mouse.move(b["x"] + 5, b["y"] + 5, steps=8); page.wait_for_timeout(200)
        page.screenshot(path=f"{OUT}/{name}-drag.png")
        page.mouse.up(); page.wait_for_timeout(500)
        page.screenshot(path=f"{OUT}/{name}-dialog.png")
        page.keyboard.press("Escape")
    if new and mobile:
        page.locator(".cal-day").nth(5).tap(); page.locator(".cal-day").nth(9).tap(); page.wait_for_timeout(600)
        page.screenshot(path=f"{OUT}/{name}-dialog.png")
    ctx.close()

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(); new = seed(pg); pg.close()
    for scheme in ("light", "dark"):
        shoot(b, f"desk-{scheme}", {"width": 1600, "height": 900}, scheme, False, new)
        shoot(b, f"phone-{scheme}", {"width": 390, "height": 844}, scheme, True, new)
    b.close()
