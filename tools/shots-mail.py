"""Mail: screenshot each view, desktop/phone x light/dark (sample mail, -no-auth)."""
import os, sys
from playwright.sync_api import sync_playwright, expect
BASE, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
errors = []


def watch(page):
    page.on("console", lambda m: m.type == "error" and errors.append(m.text))
    page.on("pageerror", lambda e: errors.append(str(e)))


def snap(page, name, wait=400):
    page.wait_for_timeout(wait)
    page.screenshot(path=f"{OUT}/{name}.png")


def esc(page):
    page.keyboard.press("Escape"); page.wait_for_timeout(200)


def filters(page, n):
    """The Filters page of the search, then its precise dates and calendar."""
    page.locator(".filters-button").click(); snap(page, f"{n}-filters", 500)
    page.locator(".filters-page .segmented button", has_text="Dates").click(); snap(page, f"{n}-filters-dates", 500)
    if page.locator(".filters-page .date-button").count():
        # "Dates" opens the calendar of the first day (kit dateField).
        if not page.locator(".date-popover").count():
            page.locator(".filters-page .date-button").first.click()
        snap(page, f"{n}-filters-calendar", 500)
        page.locator(".cal-day:not(.outside)", has_text="12").first.click(); page.wait_for_timeout(300)
        snap(page, f"{n}-filters-picked", 400)
    page.locator(".filters-page .button.primary").click(); page.wait_for_timeout(400)


def desktop(b, scheme):
    ctx = b.new_context(viewport={"width": 1600, "height": 900}, color_scheme=scheme)
    page = ctx.new_page(); watch(page); page.goto(BASE)
    expect(page.locator("#thread-list .thread-row")).to_have_count(4)
    n = f"desk-{scheme}"
    page.keyboard.press("+")
    snap(page, f"{n}-inbox", 900)
    page.keyboard.press("j"); snap(page, f"{n}-newsletter", 900)
    page.locator("#thread-list .thread-row").first.click(button="right"); snap(page, f"{n}-context")
    esc(page)
    page.keyboard.press("?"); snap(page, f"{n}-help"); esc(page)
    page.keyboard.press("c"); snap(page, f"{n}-compose"); esc(page)
    if page.locator(".modal").count(): page.get_by_role("button", name="Discard").click(); page.wait_for_timeout(200)
    page.keyboard.press("/"); page.locator("#search-input").fill("lab"); snap(page, f"{n}-search", 700)
    filters(page, n); esc(page)
    page.keyboard.press("m"); snap(page, f"{n}-move"); esc(page)
    page.locator("#settings-menu").click(); snap(page, f"{n}-settings"); esc(page)
    page.set_viewport_size({"width": 1000, "height": 700}); snap(page, f"{n}-narrow", 600)
    ctx.close()


def phone(b, scheme):
    ctx = b.new_context(viewport={"width": 390, "height": 844}, color_scheme=scheme,
                        is_mobile=True, has_touch=True, device_scale_factor=2)
    page = ctx.new_page(); watch(page); page.goto(BASE)
    expect(page.locator("#thread-list .thread-row")).to_have_count(4)
    n = f"phone-{scheme}"
    snap(page, f"{n}-list", 900)
    if page.locator(".tabbar").count():
        page.locator(".tab[data-tab=folders]").tap(); snap(page, f"{n}-folders", 600)
        page.locator(".nav-section").first.tap(); page.wait_for_timeout(300)
        page.locator("#folders .folder-row", has_text="Archive").tap(); snap(page, f"{n}-folder", 700)
        page.locator(".tab[data-tab=inbox]").tap(); page.wait_for_timeout(600)
    else:
        page.locator("#menu-toggle").tap(); snap(page, f"{n}-folders", 600)
        page.touchscreen.tap(375, 420); page.wait_for_timeout(500)
    page.locator("#thread-list .thread-row").nth(1).tap(); snap(page, f"{n}-reader", 1000)
    page.locator(".more-actions").tap(); snap(page, f"{n}-more", 600)
    esc(page)
    page.locator(".back-button").tap(); page.wait_for_timeout(500)
    (page.locator(".tab[data-tab=search]") if page.locator(".tabbar").count() else page.locator("#search-button")).tap()
    page.locator("#search-input").fill("lab"); snap(page, f"{n}-search", 700)
    filters(page, n)
    page.locator(".search-header .icon-button").first.tap(); page.wait_for_timeout(400)
    page.locator("#fab").tap(); snap(page, f"{n}-compose", 700)
    ctx.close()


with sync_playwright() as p:
    b = p.chromium.launch()
    for scheme in ("light", "dark"):
        for f in (desktop, phone):
            try:
                f(b, scheme)
            except Exception as e:
                print(f"{f.__name__} {scheme}: {e}".splitlines()[0])
    b.close()
print("JS errors:", errors or "none")
