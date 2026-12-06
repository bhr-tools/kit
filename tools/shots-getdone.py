"""GetDone: screenshot each view, desktop/phone x light/dark (-no-auth, seeded through the UI)."""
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


def esc(page, n=1):
    for _ in range(n):
        page.keyboard.press("Escape"); page.wait_for_timeout(200)


def seed(b):
    page = b.new_page(viewport={"width": 1600, "height": 900}); watch(page); page.goto(BASE)
    expect(page.locator("#view-title")).to_have_text("Inbox")
    page.locator(".add-task").first.click()
    for t in ["Buy bread tomorrow 18h p1 @Bakery", "Call the bank friday", "Water plants every sunday",
              "Renew passport 15/12 p2", "Read the RO notes"]:
        page.locator(".composer-title").fill(t); page.keyboard.press("Enter"); page.wait_for_timeout(300)
    esc(page)
    page.locator("#add-project").click()
    page.get_by_placeholder("e.g. Work, Home, Finances").fill("Work")
    page.get_by_role("button", name="Create", exact=True).click()
    expect(page.locator("#view-title")).to_have_text("Work")
    page.locator(".add-task").first.click()
    for t in ["Prepare the quarterly review tomorrow 9am p2", "Book meeting room", "Send the slides next monday"]:
        page.locator(".composer-title").fill(t); page.keyboard.press("Enter"); page.wait_for_timeout(300)
    esc(page)
    page.wait_for_timeout(500)
    page.close()


def desktop(b, scheme):
    ctx = b.new_context(viewport={"width": 1600, "height": 900}, color_scheme=scheme, timezone_id="Europe/Paris")
    page = ctx.new_page(); watch(page); page.goto(BASE)
    expect(page.locator("#tasks .task-row").first).to_be_visible()
    n = f"desk-{scheme}"
    snap(page, f"{n}-inbox", 700)
    page.keyboard.press("?"); snap(page, f"{n}-help"); esc(page)
    # t on the first task: the date popover.
    page.keyboard.press("j"); page.keyboard.press("t"); snap(page, f"{n}-date-key"); esc(page)
    # Inline composer, date chip.
    page.locator(".add-task").first.click(); page.locator(".composer-title").fill("Pay rent")
    page.locator(".composer .chip").first.click(); snap(page, f"{n}-date-composer"); esc(page)
    page.locator(".composer").get_by_role("button", name="Cancel").click()
    page.get_by_role("button", name="Discard").click(); page.wait_for_timeout(300)
    # Details, due field.
    page.locator("#tasks .task-row", has_text="Buy bread").click(); snap(page, f"{n}-detail")
    page.locator(".field-button.due").click(); snap(page, f"{n}-date-detail")
    if page.locator(".datepicker .time-input").count():
        page.locator(".datepicker .time-input").click(); page.keyboard.press("ArrowDown"); snap(page, f"{n}-date-time")
        esc(page)
    page.locator(".popover input").first.fill("fri 9am"); snap(page, f"{n}-date-typed"); esc(page, 2)
    # Selection bar, group date.
    rows = page.locator("#tasks .task-row")
    rows.nth(0).click(modifiers=["Control"]); rows.nth(1).click(modifiers=["Control"])
    snap(page, f"{n}-selection")
    page.locator("#selection-bar .selection-action", has_text="Date").click(); snap(page, f"{n}-date-group"); esc(page, 2)
    page.locator('.nav-item[data-nav="upcoming"]').click(); snap(page, f"{n}-upcoming", 600)
    page.locator(".project-row:visible", has_text="Work").first.click(); snap(page, f"{n}-project", 600)
    ctx.close()


def phone(b, scheme):
    ctx = b.new_context(viewport={"width": 390, "height": 844}, color_scheme=scheme, is_mobile=True,
                        has_touch=True, device_scale_factor=2, timezone_id="Europe/Paris")
    page = ctx.new_page(); watch(page); page.goto(BASE)
    expect(page.locator("#tasks .task-row").first).to_be_visible()
    n = f"phone-{scheme}"
    snap(page, f"{n}-inbox", 700)
    page.locator('.tab[data-tab="projects"]').tap(); snap(page, f"{n}-projects")
    page.locator('.tab[data-tab="inbox"]').tap(); page.wait_for_timeout(400)
    page.locator("#fab").tap(); page.wait_for_timeout(400)
    page.locator(".composer-title").fill("Phone task")
    snap(page, f"{n}-quick-add")
    page.locator(".modal.quick-add .chip").first.tap(); snap(page, f"{n}-date-composer", 600)
    page.locator(".sheet-backdrop").tap(position={"x": 200, "y": 40}); page.wait_for_timeout(300)
    page.locator(".modal.quick-add .composer-submit").tap(); page.wait_for_timeout(500)
    page.wait_for_timeout(800)
    page.locator("#tasks .task-row", has_text="Buy bread").locator(".task-title").tap()
    expect(page.locator(".detail")).to_be_visible(); snap(page, f"{n}-detail", 600)
    page.wait_for_timeout(3500)  # the toast of the quick add is gone
    page.locator(".field-button.due").tap(); snap(page, f"{n}-date-detail", 600)
    page.locator(".sheet-backdrop").tap(position={"x": 200, "y": 40}); page.wait_for_timeout(300)
    page.locator(".detail-modal .modal-back").tap(); page.wait_for_timeout(300)
    page.locator("#more-button").tap(); snap(page, f"{n}-more")
    page.locator(".popover .menu-item", has_text="Select tasks").tap(); page.wait_for_timeout(400)
    page.locator("#tasks .task-row").nth(0).tap(); page.locator("#tasks .task-row").nth(1).tap()
    snap(page, f"{n}-selection")
    page.locator("#selection-bar .selection-action", has_text="Date").tap(); snap(page, f"{n}-date-group", 600)
    ctx.close()


with sync_playwright() as p:
    b = p.chromium.launch()
    seed(b)
    for scheme in ("light", "dark"):
        for f in (desktop, phone):
            try:
                f(b, scheme)
            except Exception as e:
                print(f"{f.__name__} {scheme}: {e}".splitlines()[0])
    b.close()
print("JS errors:", errors or "none")
