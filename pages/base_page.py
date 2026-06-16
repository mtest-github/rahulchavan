from playwright.async_api import Page


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    async def goto(self, url: str) -> None:
        await self.page.goto(url)
        await self.page.wait_for_load_state("networkidle")

    async def is_visible(self, selector: str) -> bool:
        return await self.page.is_visible(selector)

    async def text_content(self, selector: str) -> str | None:
        return await self.page.text_content(selector)
