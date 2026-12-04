"""Focus: seed November's sessions, then every view: timer, month (and its
selection), session dialog (date / time fields), ⋯ menu, logins, statistics, help.
Run with CMD=focus-server (APP=Focus)."""
import os, sys, datetime, random
from playwright.sync_api import sync_playwright
BASE, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
today = datetime.date.today()
first = today.replace(day=1)
prev = (first - datetime.timedelta(days=1)).replace(day=1)
PROJECTS = ["maths", "physics", "lab report", "reading", "a rather long project name for the legend"]


def api(page, method, path, body=None):
    return page.evaluate("""async ([m, p, b]) => { const r = await fetch('/api' + p, {method: m, headers: {'Content-Type': 'application/json'}, body: b === null ? undefined : JSON.stringify(b)}); return [r.status, await r.text()]; }""", [method, path, body])


def seed(page):
    page.goto(BASE); page.wait_for_timeout(800)
    rnd = random.Random(7)
    d = prev
    while d < first:
        hour = 8
        for _ in range(rnd.randint(0, 3)):
            start = hour + rnd.randint(0, 2)
            length = rnd.choice([30, 45, 60, 90, 120])
            p = rnd.choice(PROJECTS)
            s = datetime.datetime.combine(d, datetime.time(start, 0))
            e = s + datetime.timedelta(minutes=length)
            api(page, "POST", "/sessions", {"project_name": p, "mode": "pomodoro", "start_time": s.isoformat(timespec="minutes"), "end_time": e.isoformat(timespec="minutes")})
            hour = start + 3
        d += datetime.timedelta(days=1)
    # One session over midnight.
    api(page, "POST", "/sessions", {"project_name": "reading", "mode": "free", "start_time": f"{prev.replace(day=20)}T22:30", "end_time": f"{prev.replace(day=21)}T01:15"})


def shoot(browser, name, vp, scheme, mobile):
    ctx = browser.new_context(viewport=vp, color_scheme=scheme, is_mobile=mobile, has_touch=mobile, device_scale_factor=2 if mobile else 1, timezone_id="Europe/Paris")
    page = ctx.new_page(); page.goto(BASE); page.wait_for_timeout(1200)
    tap = (lambda loc: loc.tap()) if mobile else (lambda loc: loc.click())
    def close_all():
        for _ in range(4):
            if not page.locator(".modal, .popover").count():
                break
            page.keyboard.press("Escape"); page.wait_for_timeout(250)
    S = lambda n, full=False: page.screenshot(path=f"{OUT}/{name}-{n}.png", full_page=full)
    S("timer")
    tap(page.locator(".nav-tab[data-tab=tab-month]")); page.wait_for_timeout(400)
    tap(page.locator("#month-stepper .stepper-arrow").first); page.wait_for_timeout(600)
    S("month"); S("month-full", True)
    blocks = page.locator(".session-block")
    # The session dialog.
    tap(blocks.nth(3)); page.wait_for_timeout(500)
    S("edit")
    if page.locator(".modal .time-input").count():
        tap(page.locator(".modal .time-input").last); page.wait_for_timeout(300)
        S("edit-time")
        page.keyboard.press("Escape")
        tap(page.locator(".modal .date-button").first); page.wait_for_timeout(400)
        S("edit-date")
        page.keyboard.press("Escape"); page.wait_for_timeout(200)
    close_all()
    # Selection.
    if not mobile and page.locator(".selection-bar").count():
        blocks.nth(2).click(modifiers=["Control"]); blocks.nth(5).click(modifiers=["Control"]); blocks.nth(8).click(modifiers=["Shift"])
        page.wait_for_timeout(300)
        if page.locator(".selection-bar:not([hidden])").count():
            S("select")
            page.locator(".selection-bar .selection-action", has_text="Project").click(); page.wait_for_timeout(400)
            S("select-project")
            page.keyboard.press("Escape"); page.wait_for_timeout(200)
            page.keyboard.press("Escape"); page.wait_for_timeout(200)
    tap(page.locator("#btn-more-menu")); page.wait_for_timeout(300)
    S("menu")
    sel = page.locator(".menu-item, [role=menuitem]", has_text="Select")
    if mobile and sel.count():
        tap(sel.first); page.wait_for_timeout(300)
        tap(blocks.nth(2)); tap(blocks.nth(5)); page.wait_for_timeout(300)
        S("select")
        tap(page.locator(".selection-bar .selection-action", has_text="Project")); page.wait_for_timeout(400)
        S("select-project")
        close_all()
        tap(page.locator(".selection-close")); page.wait_for_timeout(200)
    else:
        page.keyboard.press("Escape"); page.wait_for_timeout(200)
    # Add activity.
    tap(page.locator("#btn-add-activity, .fab").locator("visible=true").first); page.wait_for_timeout(500)
    S("add")
    close_all()
    # The logins (or connected apps) of the menu.
    tap(page.locator("#btn-more-menu")); page.wait_for_timeout(300)
    item = page.get_by_text("Connected apps").or_(page.get_by_text("Command-line logins"))
    if item.count():
        tap(item.first); page.wait_for_timeout(500)
        S("logins")
    close_all()
    tap(page.locator(".nav-tab[data-tab=tab-stats]")); page.wait_for_timeout(500)
    tap(page.locator("#stats-stepper .stepper-arrow").first); page.wait_for_timeout(800)
    S("stats", True)
    tap(page.locator("#stats-periods .segmented-btn[data-period=year]")); page.wait_for_timeout(800)
    S("stats-year", True)
    if not mobile:
        tap(page.locator(".nav-tab[data-tab=tab-timer]")); page.wait_for_timeout(300)
        page.keyboard.press("?"); page.wait_for_timeout(300)
        S("help")
    ctx.close()


with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(); seed(pg)
    # A command-line login, to list it.
    pg.evaluate("fetch('/api/cli-token', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({name: 'Command line · laptop'})})")
    pg.wait_for_timeout(300); pg.close()
    for scheme in ("light", "dark"):
        shoot(b, f"desk-{scheme}", {"width": 1600, "height": 900}, scheme, False)
        shoot(b, f"phone-{scheme}", {"width": 390, "height": 844}, scheme, True)
    b.close()
