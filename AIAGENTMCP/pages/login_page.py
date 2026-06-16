from config.settings import TEST_URL
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_INPUT = "input[name='username']"
    PASSWORD_INPUT = "input[name='password']"
    SUBMIT_BUTTON = "button[id='submit']"
    SUCCESS_MESSAGE = "text=Congratulations"

    async def navigate(self) -> None:
        await self.goto(TEST_URL)

    async def submit(self, username: str, password: str) -> None:
        await self.page.fill(self.USERNAME_INPUT, username)
        await self.page.fill(self.PASSWORD_INPUT, password)
        await self.page.click(self.SUBMIT_BUTTON)
        await self.page.wait_for_load_state("networkidle")

    async def is_success(self) -> bool:
        return await self.page.is_visible(self.SUCCESS_MESSAGE)

    async def body_text(self) -> str | None:
        return await self.text_content("body")
