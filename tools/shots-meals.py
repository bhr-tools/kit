"""Meals: seed the same data, then screenshot each view and pushed page
(recipe sheet, recipe editor, aisles, help, picker): desktop/phone x light/dark."""
import os, sys
from playwright.sync_api import sync_playwright, expect
BASE, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)

def go(page, key):
    page.keyboard.press("Escape"); page.keyboard.press(key); page.wait_for_timeout(300)

def seed(page):
    page.goto(BASE); expect(page.locator(".view-title")).to_have_text("Plan")
    for t, ing in [("Bolognaise de lentilles", "lentilles\noignon\ncarottes\nail\ntomates concassées"),
                   ("Chili sin carne", "oignon\npatate douce\nharicots rouges"),
                   ("Riz courgette", "riz\ncourgettes\nchèvre")]:
        go(page, "2"); page.get_by_role("button", name="New recipe").click()
        page.fill(".modal.recipe input", t); page.fill(".modal.recipe textarea >> nth=0", ing)
        page.get_by_role("button", name="Save").click(); expect(page.locator(".modal.recipe")).to_have_count(0)
    for i, q in [(0, "bolo"), (3, "chili")]:
        go(page, "1"); page.locator(".slot").nth(i).click(); page.fill(".picker-input", q)
        page.keyboard.press("Enter"); expect(page.locator(".modal-overlay")).to_have_count(0)
    go(page, "3"); page.fill(".add-item input", "Paquito citron"); page.keyboard.press("Enter")
    page.wait_for_timeout(500)

def shoot(browser, name, vp, scheme, mobile):
    ctx = browser.new_context(viewport=vp, color_scheme=scheme, is_mobile=mobile, has_touch=mobile,
                              device_scale_factor=2 if mobile else 1)
    page = ctx.new_page(); page.goto(BASE); page.wait_for_timeout(800)
    tabs = [("plan", "1"), ("recipes", "2"), ("shopping", "3")]
    for v, k in tabs:
        if mobile:
            page.locator(".tabbar button:visible, .tabbar a:visible").nth(int(k)-1).click()
        else:
            go(page, k)
        page.wait_for_timeout(600)
        page.screenshot(path=f"{OUT}/{name}-{v}.png")
    def tab(k):
        if mobile: page.locator(".tabbar button:visible, .tabbar a:visible").nth(int(k)-1).click()
        else: go(page, k)
        page.wait_for_timeout(500)
    tab("2"); page.locator(".list .row").first.click(); page.wait_for_timeout(600)
    page.screenshot(path=f"{OUT}/{name}-recipe-sheet.png")
    page.locator(".modal-footer .button:has-text('Edit')").click(); page.wait_for_timeout(600)
    page.screenshot(path=f"{OUT}/{name}-recipe-edit.png")
    page.keyboard.press("Escape"); page.wait_for_timeout(400); page.keyboard.press("Escape"); page.wait_for_timeout(500)
    tab("3"); page.locator(".header-actions .button:has-text('Aisles')").click(); page.wait_for_timeout(600)
    page.screenshot(path=f"{OUT}/{name}-aisles.png")
    page.keyboard.press("Escape"); page.wait_for_timeout(500)
    if not mobile:
        go(page, "1"); page.keyboard.press("?"); page.wait_for_timeout(400)
        page.screenshot(path=f"{OUT}/{name}-help.png"); page.keyboard.press("Escape")
        page.locator(".slot").nth(1).click(); page.wait_for_timeout(400)
        page.screenshot(path=f"{OUT}/{name}-picker.png")
    else:
        page.locator(".tabbar button:visible, .tabbar a:visible").nth(0).click(); page.wait_for_timeout(400)
        page.locator(".slot").nth(1).click(); page.wait_for_timeout(700)
        page.screenshot(path=f"{OUT}/{name}-picker.png")
    ctx.close()

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(); seed(pg); pg.close()
    for scheme in ("light", "dark"):
        shoot(b, f"desk-{scheme}", {"width": 1600, "height": 900}, scheme, False)
        shoot(b, f"phone-{scheme}", {"width": 390, "height": 844}, scheme, True)
    b.close()
