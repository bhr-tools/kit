"""Inventory: seed its e2e items, then screenshot each view, desktop/phone x light/dark (-no-auth)."""
import ast, os, sys
from playwright.sync_api import sync_playwright, expect
BASE, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../Inventory/tests/e2e/smoke.py")).read()
SEED = next(ast.literal_eval(n.value) for n in ast.parse(src).body
            if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "SEED")
errors = []


def watch(page):
    page.on("console", lambda m: m.type == "error" and errors.append(m.text))
    page.on("pageerror", lambda e: errors.append(str(e)))


def snap(page, name, wait=400):
    page.wait_for_timeout(wait)
    page.screenshot(path=f"{OUT}/{name}.png")


def esc(page):
    page.keyboard.press("Escape"); page.wait_for_timeout(250)


def seed(page):
    for item in SEED:
        assert page.request.post(f"{BASE}/api/items", data=item).status == 201
    assert page.request.put(f"{BASE}/api/boxes/A", data={"slots": 24, "columns": 6}).ok
    assert page.request.post(f"{BASE}/api/items", data=GEAR).status == 201


GEAR = {"kind": "gear", "name": "Perceuse visseuse", "type": "power tool", "brand": "Makita", "model": "DHP482",
        "serial": "SN 4821-77", "warranty_until": "2027-03-31", "tags": ["power"]}


def desktop(b, scheme):
    ctx = b.new_context(viewport={"width": 1600, "height": 900}, color_scheme=scheme)
    page = ctx.new_page(); watch(page); page.goto(BASE); n = f"desk-{scheme}"
    expect(page.locator("#results .row").first).to_be_visible()
    snap(page, f"{n}-list", 700)
    page.keyboard.press("Escape"); page.keyboard.press("j"); snap(page, f"{n}-cursor")
    page.keyboard.press("e"); snap(page, f"{n}-edit", 600); esc(page); esc(page)
    page.keyboard.press("b"); snap(page, f"{n}-grid", 600); esc(page)
    page.keyboard.press("T"); snap(page, f"{n}-tags", 600); esc(page)
    page.keyboard.press("?"); snap(page, f"{n}-help", 600); esc(page)
    page.keyboard.press("2"); snap(page, f"{n}-gear", 600)
    page.keyboard.press("3"); snap(page, f"{n}-shopping", 600)
    page.keyboard.press("1"); page.keyboard.press("d"); snap(page, f"{n}-deleted", 500); page.keyboard.press("u")
    page.wait_for_timeout(500)
    rows = page.locator("#results .row[data-id]")
    rows.nth(1).click(modifiers=["Control"]); rows.nth(3).click(modifiers=["Control"]); snap(page, f"{n}-select", 500)
    esc(page)
    page.keyboard.press("2"); page.keyboard.press("e"); snap(page, f"{n}-gear-edit", 600)
    page.locator(".date-button").click(); snap(page, f"{n}-gear-calendar", 500)
    esc(page); esc(page)
    ctx.close()


def phone(b, scheme):
    ctx = b.new_context(viewport={"width": 390, "height": 844}, color_scheme=scheme,
                        is_mobile=True, has_touch=True, device_scale_factor=2)
    page = ctx.new_page(); watch(page); page.goto(BASE); n = f"phone-{scheme}"
    expect(page.locator("#results .row").first).to_be_visible()
    snap(page, f"{n}-list", 700)
    page.locator("#results .row").first.tap(); snap(page, f"{n}-detail", 700)
    esc(page)
    page.locator("#results .row").first.tap(); page.wait_for_timeout(500)
    page.keyboard.press("e"); snap(page, f"{n}-edit", 700)
    esc(page); esc(page)
    rows = page.locator("#results .row[data-id]")
    try:  # select mode (⋯ → Select items), since kit v0.1.20
        page.locator("#more-button").tap(); page.wait_for_timeout(300)
        page.locator(".menu-item", has_text="Select items").tap(timeout=2000)
        rows.nth(0).tap(); rows.nth(2).tap(); snap(page, f"{n}-select", 500)
        page.locator(".selection-close").tap(); page.wait_for_timeout(300)
    except Exception:
        esc(page)
    page.locator("#tab-gear").tap(); page.wait_for_timeout(400)
    rows.first.tap(); page.wait_for_timeout(600)
    page.locator(".preview-sheet .modal-action").tap(); snap(page, f"{n}-gear-edit", 700)
    page.locator(".date-button").tap(); snap(page, f"{n}-gear-calendar", 600)
    ctx.close()


with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(); pg.goto(BASE); seed(pg); pg.close()
    for scheme in ("light", "dark"):
        for f in (desktop, phone):
            try:
                f(b, scheme)
            except Exception as e:
                print(f"{f.__name__} {scheme}: {e}".splitlines()[0])
    b.close()
print("JS errors:", errors or "none")
