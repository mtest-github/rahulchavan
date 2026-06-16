import pytest_asyncio
from playwright.async_api import async_playwright
from config.settings import BROWSER_HEADLESS


@pytest_asyncio.fixture
async def page():
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch(headless=BROWSER_HEADLESS)
        page = await browser.new_page()
        yield page
        await browser.close()
