import pytest
from pages.login_page import LoginPage
from config.settings import VALID_PASSWORD, VALID_USERNAME


class TestInvalidLoginScenarios:
    @pytest.mark.asyncio
    @pytest.mark.parametrize(
        "username,password,case",
        [
            ("", "", "empty_username_and_password"),
            (VALID_USERNAME, "", "empty_password"),
            ("", VALID_PASSWORD, "empty_username"),
            ("wronguser", VALID_PASSWORD, "invalid_username"),
            (VALID_USERNAME, "WrongPassword", "invalid_password"),
            ("wronguser", "WrongPassword", "invalid_username_and_password"),
        ],
    )
    async def test_invalid_login_combinations(self, page, username, password, case):
        login_page = LoginPage(page)
        await login_page.navigate()
        await login_page.submit(username, password)
        # For empty fields, the form may not submit or may stay on login page
        # For invalid credentials, the page may show an error or reload the form
        assert await page.is_visible(login_page.USERNAME_INPUT), f"Failed case: {case} - Username field should remain visible"

    @pytest.mark.asyncio
    async def test_invalid_login_with_wrong_password_keeps_form(self, page):
        login_page = LoginPage(page)
        await login_page.navigate()
        await login_page.submit("wronguser", "WrongPassword")
        # Check that the login form elements remain on the page
        assert await page.is_visible(login_page.USERNAME_INPUT), "Username field should still be visible after failed login"
        assert await page.is_visible(login_page.PASSWORD_INPUT), "Password field should still be visible after failed login"

    @pytest.mark.asyncio
    async def test_empty_credentials_does_not_submit(self, page):
        login_page = LoginPage(page)
        await login_page.navigate()
        # Try to submit with empty credentials
        await page.fill(login_page.USERNAME_INPUT, "")
        await page.fill(login_page.PASSWORD_INPUT, "")
        await page.click(login_page.SUBMIT_BUTTON)
        await page.wait_for_load_state("networkidle")
        # After submission attempt, form should still be visible
        assert await page.is_visible(login_page.USERNAME_INPUT), "Form should remain after empty submission"
