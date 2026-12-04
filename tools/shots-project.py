"""Project: seed it with its e2e proposal, then screenshot each view, desktop/phone x light/dark (-no-auth)."""
import ast, os, sys
from playwright.sync_api import sync_playwright, expect
BASE, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
errors = []

# The seed of the e2e test (its functions call, day, seed), without running its main.
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../Project/tests/e2e/smoke.py")).read()
mod = ast.parse(src)
mod.body = [n for n in mod.body if isinstance(n, (ast.Import, ast.ImportFrom)) or
            (isinstance(n, ast.FunctionDef) and n.name in ("call", "day", "seed"))]
ns = {"BASE": BASE}
exec(compile(mod, "smoke.py", "exec"), ns)
ns["BASE"] = BASE


def watch(page):
    page.on("console", lambda m: m.type == "error" and errors.append(m.text))
    page.on("pageerror", lambda e: errors.append(str(e)))


def snap(page, name, wait=400, full=False):
    page.wait_for_timeout(wait)
    page.screenshot(path=f"{OUT}/{name}.png", full_page=full)


def esc(page):
    page.keyboard.press("Escape"); page.wait_for_timeout(250)


def desktop(b, scheme):
    ctx = b.new_context(viewport={"width": 1600, "height": 900}, color_scheme=scheme)
    page = ctx.new_page(); watch(page); page.goto(BASE + "/#today"); n = f"desk-{scheme}"
    expect(page.locator(".card").first).to_be_visible()
    snap(page, f"{n}-today", 700)
    page.locator(".card-toggle").first.click(); snap(page, f"{n}-today-open")
    page.locator(".chart").scroll_into_view_if_needed(); snap(page, f"{n}-today-chart")
    page.keyboard.press("2"); page.locator(".list-item", has_text="IDM 2").click(); snap(page, f"{n}-project")
    page.locator(".step").nth(1).locator(".step-title").click(); page.keyboard.press("e")
    page.locator(".modal .date-button").click(); snap(page, f"{n}-milestone-cal"); esc(page); esc(page)
    page.get_by_role("button", name="Edit", exact=True).click(); snap(page, f"{n}-project-dialog")
    page.locator(".modal .date-button").click(); snap(page, f"{n}-project-cal"); esc(page); esc(page)
    page.keyboard.press("3"); snap(page, f"{n}-deadlines")
    page.get_by_role("button", name="6 weeks").click(); snap(page, f"{n}-deadlines-6w")
    page.get_by_role("button", name="All").click(); snap(page, f"{n}-deadlines-all")
    page.keyboard.press("4"); snap(page, f"{n}-links", 600)
    page.keyboard.press(","); snap(page, f"{n}-settings", 600); esc(page)
    page.keyboard.press("?"); snap(page, f"{n}-help", 600); esc(page)
    ctx.close()


def phone(b, scheme):
    ctx = b.new_context(viewport={"width": 390, "height": 844}, color_scheme=scheme,
                        is_mobile=True, has_touch=True, device_scale_factor=2)
    page = ctx.new_page(); watch(page); page.goto(BASE + "/#today"); n = f"phone-{scheme}"
    expect(page.locator(".card").first).to_be_visible()
    snap(page, f"{n}-today", 700)
    page.locator(".card-toggle").first.tap(); snap(page, f"{n}-today-open")
    page.locator(".chart").scroll_into_view_if_needed(); snap(page, f"{n}-today-chart")
    page.locator(".tabbar .tab", has_text="Projects").tap(); snap(page, f"{n}-projects")
    page.locator(".list-item", has_text="IDM 2").tap(); snap(page, f"{n}-project")
    page.get_by_role("button", name="Edit", exact=True).tap(); snap(page, f"{n}-project-dialog", 600); esc(page)
    page.locator(".tabbar .tab", has_text="Deadlines").tap(); snap(page, f"{n}-deadlines")
    page.locator(".tabbar .tab", has_text="Links").tap(); snap(page, f"{n}-links", 600)
    ctx.close()


with sync_playwright() as p:
    ns["seed"]()
    b = p.chromium.launch()
    for scheme in ("light", "dark"):
        for f in (desktop, phone):
            try:
                f(b, scheme)
            except Exception as e:
                print(f"{f.__name__} {scheme}: {e}".splitlines()[0])
    b.close()
print("JS errors:", errors or "none")
