"""Calendar: seed a week of events, then screenshot each view, desktop/phone x light/dark (-no-auth).
The clock is frozen on Monday 26 October 2026, 09:30 (Paris), as in Calendar's e2e."""
import os, sys
from datetime import datetime
from zoneinfo import ZoneInfo
from playwright.sync_api import sync_playwright, expect
BASE, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
NOW = datetime(2026, 10, 26, 9, 30, tzinfo=ZoneInfo("Europe/Paris"))
errors = []
EVENTS = [("Deep work", "2026-10-26T10:00", "2026-10-26T12:00"), ("Lunch with Léa", "2026-10-26T12:30", "2026-10-26T13:30"),
          ("RO lecture", "2026-10-27T08:00", "2026-10-27T10:00"), ("Climbing", "2026-10-28T18:00", "2026-10-28T20:00"),
          ("Lab report review", "2026-10-29T14:00", "2026-10-29T15:00"), ("Gala", "2026-10-31T19:00", "2026-10-31T23:00")]


def seed(page):
    cal = page.request.get(f"{BASE}/api/calendars").json()
    cal_id = (cal.get("calendars") if isinstance(cal, dict) else cal)[0]["id"]
    for title, start, end in EVENTS:
        r = page.request.post(f"{BASE}/api/events", data={"calendar_id": cal_id, "title": title,
                              "start": start + ":00+01:00", "end": end + ":00+01:00"})
        assert r.ok, r.text()


def watch(page):
    page.on("console", lambda m: m.type == "error" and errors.append(m.text))
    page.on("pageerror", lambda e: errors.append(str(e)))


def snap(page, name, wait=400):
    page.wait_for_timeout(wait)
    page.screenshot(path=f"{OUT}/{name}.png")


def esc(page):
    page.keyboard.press("Escape"); page.wait_for_timeout(250)


def context(b, scheme, phone):
    opts = dict(timezone_id="Europe/Paris", locale="en-GB", color_scheme=scheme)
    if phone:
        opts.update(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True, device_scale_factor=2)
    else:
        opts.update(viewport={"width": 1600, "height": 900})
    ctx = b.new_context(**opts)
    page = ctx.new_page(); page.clock.install(time=NOW); watch(page); page.goto(BASE)
    expect(page.locator("#view")).to_be_visible(); page.wait_for_timeout(800)
    return ctx, page


def extra(page, n):
    """Editor details: the end-time list, the month calendar, the recurrence's Until."""
    try:
        page.locator(".editor-times .time-field input").nth(1).click(); snap(page, f"{n}-editor-endtime")
        page.locator(".editor-title").click()
        page.locator(".editor-times .date-field button").first.click(); snap(page, f"{n}-editor-datepicker"); esc(page)
        page.locator(".editor select").first.select_option(index=1); snap(page, f"{n}-editor-repeat")
    except Exception as e:
        print(f"{n} extra: {e}".splitlines()[0])


def desktop(b, scheme):
    ctx, page = context(b, scheme, False); n = f"desk-{scheme}"
    page.keyboard.press("w"); snap(page, f"{n}-week", 700)
    page.locator(".event", has_text="Deep work").first.click(); snap(page, f"{n}-event")
    page.keyboard.press("e"); snap(page, f"{n}-editor")
    extra(page, n); esc(page); esc(page)
    page.keyboard.press("m"); snap(page, f"{n}-month", 700)
    page.keyboard.press("d"); snap(page, f"{n}-day", 700)
    page.keyboard.press("q"); snap(page, f"{n}-quickadd"); esc(page); esc(page)
    page.keyboard.press("?"); snap(page, f"{n}-help"); esc(page)
    page.keyboard.press(":"); page.keyboard.type("15 nov"); snap(page, f"{n}-goto"); esc(page); esc(page)
    page.keyboard.press("/"); snap(page, f"{n}-search", 700); esc(page); esc(page)
    page.locator("#settings-menu").click(); snap(page, f"{n}-settings"); esc(page)
    ctx.close()


def phone(b, scheme):
    ctx, page = context(b, scheme, True); n = f"phone-{scheme}"
    snap(page, f"{n}-view", 700)
    if page.locator(".tabbar").count():
        page.locator(".tab[data-tab=calendars]").tap(); snap(page, f"{n}-drawer", 600)
        page.locator(".tab[data-tab=week]").tap(); snap(page, f"{n}-week", 700)
        page.locator(".tab[data-tab=month]").tap(); snap(page, f"{n}-month", 700)
        page.locator(".tab[data-tab=day]").tap(); page.wait_for_timeout(500)
    else:
        page.locator("#menu-toggle").tap(); snap(page, f"{n}-drawer", 600)
        page.touchscreen.tap(375, 420); page.wait_for_timeout(500)
    page.locator(".event", has_text="Deep work").first.tap(); snap(page, f"{n}-event", 700)
    page.keyboard.press("Enter"); snap(page, f"{n}-editor", 700)
    try:
        page.locator(".editor-times .date-field button").first.tap(); snap(page, f"{n}-editor-datepicker", 600); esc(page)
    except Exception as e:
        print(f"{n} datepicker: {e}".splitlines()[0])
    esc(page); esc(page)
    page.locator("#fab").tap(); snap(page, f"{n}-add", 700)
    ctx.close()


with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(); seed(pg); pg.close()
    for scheme in ("light", "dark"):
        for f in (desktop, phone):
            try:
                f(b, scheme)
            except Exception as e:
                print(f"{f.__name__} {scheme}: {e}".splitlines()[0])
    b.close()
print("JS errors:", errors or "none")
