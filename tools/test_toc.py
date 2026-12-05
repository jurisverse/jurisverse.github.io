#!/usr/bin/env python3
"""Regression: only second-level content headings collapse their sections.

Usage: python3 tools/test_toc.py contracts-1.html landmarks.html
Requires Playwright Chromium.
"""
import asyncio
import sys
from pathlib import Path
from playwright.async_api import async_playwright

async def exercise(browser, path, width):
    page = await browser.new_page(viewport={"width": width, "height": 900})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    await page.goto(path.resolve().as_uri(), wait_until="domcontentloaded")
    mobile = width <= 900
    toc = page.locator("nav.toc")
    menu = page.locator("#cbtn")
    heading = page.locator("main > .unit.cur .body > h3.section-heading").first
    toggle = heading.locator("button.section-toggle")
    assert await heading.count() == 1, (path, width, "section heading missing")
    assert await toggle.get_attribute("aria-expanded") == "true"
    assert await page.locator("main > .unit.cur header h2").first.is_visible()

    if mobile:
        assert await menu.is_visible()
        assert await menu.get_attribute("aria-expanded") == "false"
        await menu.click()
        assert await toc.evaluate("(el) => el.classList.contains('open')")
        await menu.click()
        assert not await toc.evaluate("(el) => el.classList.contains('open')")
    else:
        # First-level table of contents must stay visible, not toggle on desktop.
        assert not await menu.is_visible()
        assert await page.locator("#tocl > li > a").first.is_visible()
        assert not await toc.evaluate("(el) => el.classList.contains('collapsed')")

    panel = heading.locator("xpath=following-sibling::*[1]")
    assert await panel.evaluate("(el) => el.classList.contains('section-content')")
    await toggle.click()
    assert await panel.evaluate("(el) => el.hidden")
    assert await toggle.get_attribute("aria-expanded") == "false"
    assert await heading.is_visible()
    assert await page.locator("main > .unit.cur header h2").first.is_visible()
    await toggle.click()
    assert not await panel.evaluate("(el) => el.hidden")

    # A deep link to an H3 must expand it if it had previously been collapsed.
    await toggle.click()
    anchor = await heading.get_attribute("id")
    await page.evaluate("(h) => { location.hash = '#' + h }", anchor)
    await page.wait_for_timeout(100)
    assert await toggle.get_attribute("aria-expanded") == "true", (path, width, "deep link restores section")
    assert not await panel.evaluate("(el) => el.hidden")

    # Second-level TOC entry must toggle the SAME H3 section both ways.
    sublink = page.locator("nav.toc .secs a").first
    assert await sublink.count() == 1, (path, width, "missing second-level TOC")
    if mobile:
        await menu.click()
    await sublink.click()
    assert await toggle.get_attribute("aria-expanded") == "false", (path, width, "TOC click closes section")
    assert await sublink.get_attribute("aria-expanded") == "false"
    assert await panel.evaluate("(el) => el.hidden")
    if mobile:
        await menu.click()
    await sublink.click()
    assert await toggle.get_attribute("aria-expanded") == "true", (path, width, "TOC click reopens section")
    assert await sublink.get_attribute("aria-expanded") == "true"
    assert not await panel.evaluate("(el) => el.hidden")

    # Clicking the level-one TOC link navigates without collapsing the desktop sidebar.
    if mobile:
        await menu.click()
    await page.locator("#tocl > li > a[href='#u2']").first.click()
    assert await page.evaluate("location.hash") == "#u2"
    if mobile:
        assert await menu.get_attribute("aria-expanded") == "false"
    else:
        assert await page.locator("#tocl > li > a").first.is_visible()
        assert not await toc.evaluate("(el) => el.classList.contains('collapsed')")
    assert not errors, (path, width, errors)
    print(f"PASS {path.name}: {width}px, H3-only toggle, deep link, TOC navigation")
    await page.close()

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
