import pytest
from pages.login_page import LoginPage
from config.settings import VALID_PASSWORD, VALID_USERNAME


class TestValidLoginScenarios:
    @pytest.mark.asyncio
    async def test_valid_login_with_correct_credentials(self, page):
        login_page = LoginPage(page)
        await login_page.navigate()
        await login_page.submit(VALID_USERNAME, VALID_PASSWORD)
        assert await login_page.is_success(), "Expected login to be successful with valid credentials"

    @pytest.mark.asyncio
    async def test_success_message_contains_expected_text(self, page):
        login_page = LoginPage(page)
        await login_page.navigate()
        await login_page.submit(VALID_USERNAME, VALID_PASSWORD)
        body_text = await login_page.body_text()
        assert "Congratulations" in (body_text or ""), "Expected congratulations text after successful login"
