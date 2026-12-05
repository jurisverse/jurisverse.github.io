#!/usr/bin/env python3
"""Browser regression for the table-of-contents toggle and navigation.

Usage: python3 tools/test_toc.py contracts-1.html landmarks.html
Requires: pip install playwright && python -m playwright install chromium
"""
import asyncio
import sys
from pathlib import Path
from playwright.async_api import async_playwright

async def exercise(browser, path, width):
    page = await browser.new_page(viewport={"width": width, "height": 900})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    await page.goto(path.resolve().as_uri(), wait_until="domcontentloaded")
    toggle = page.locator("#cbtn")
    nav = page.locator("nav.toc")
    mobile = width <= 900

    if mobile:
        assert await toggle.get_attribute("aria-expanded") == "false", (path, width, "mobile starts closed")
        await toggle.click()
        assert await nav.evaluate("(el) => el.classList.contains('open')"), (path, width, "mobile opens")
    else:
        assert await toggle.get_attribute("aria-expanded") == "true", (path, width, "desktop starts open")
        await toggle.click()
        assert await nav.evaluate("(el) => el.classList.contains('collapsed')"), (path, width, "desktop collapses")
        await toggle.click()
        assert not await nav.evaluate("(el) => el.classList.contains('collapsed')"), (path, width, "desktop reopens")

    # Selecting a unit should navigate AND close the list without closing the unit content.
    target = page.locator("#tocl > li > a[href='#u2']").first
    await target.click()
    assert await page.evaluate("location.hash") == "#u2", (path, width, "navigation")
    assert await toggle.get_attribute("aria-expanded") == "false", (path, width, "auto close")
    if mobile:
        assert not await nav.evaluate("(el) => el.classList.contains('open')")
    else:
        assert await nav.evaluate("(el) => el.classList.contains('collapsed')")
    assert await page.locator("#u2").count() == 1
    await toggle.click()
    assert await toggle.get_attribute("aria-expanded") == "true", (path, width, "reopen")
    if mobile:
        await page.keyboard.press("Escape")
        assert await toggle.get_attribute("aria-expanded") == "false", (path, width, "escape closes")
    else:
        await toggle.click()
        assert await toggle.get_attribute("aria-expanded") == "false", (path, width, "desktop toggle closes")
    assert not errors, (path, width, errors)
    await page.close()
    print(f"PASS {path.name}: {width}px, navigation, close, reopen, Escape")

async def main():
    names = sys.argv[1:] or ["contracts-1.html", "landmarks.html"]
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for name in names:
            for width in (1280, 390):
                await exercise(browser, Path(name), width)
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
