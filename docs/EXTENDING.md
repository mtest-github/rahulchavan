# Extending the Framework

Guide to adding new pages and tests to the framework.

## Adding a New Page Object

### Step 1: Create the Page Class

Create a new file under `pages/` (e.g., `pages/dashboard_page.py`):

```python
from pages.base_page import BasePage


class DashboardPage(BasePage):
    # Define selectors as class variables
    WELCOME_MESSAGE = "text=Welcome"
    USER_PROFILE = "button[class='user-profile']"
    LOGOUT_BUTTON = "button[id='logout']"
    NAVIGATION_MENU = "nav[class='menu']"
    
    # Define page-specific methods
    async def navigate(self):
        """Navigate to dashboard page"""
        await self.goto("https://example.com/dashboard")
    
    async def get_welcome_text(self) -> str:
        """Get the welcome message text"""
        return await self.text_content(self.WELCOME_MESSAGE)
    
    async def click_user_profile(self):
        """Click on user profile button"""
        await self.page.click(self.USER_PROFILE)
    
    async def is_logout_visible(self) -> bool:
        """Check if logout button is visible"""
        return await self.is_visible(self.LOGOUT_BUTTON)
    
    async def logout(self):
        """Perform logout action"""
        await self.page.click(self.LOGOUT_BUTTON)
        await self.page.wait_for_load_state("networkidle")
```

### Step 2: Add Configuration (if needed)

Update `config/settings.py` with new URLs or credentials:

```python
# Add new URLs
DASHBOARD_URL = "https://example.com/dashboard"

# Add new credentials if needed
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"
```

## Adding New Tests

### Step 1: Create Test File

Create a new test file under `tests/` (e.g., `tests/test_dashboard.py`):

```python
import pytest
from pages.dashboard_page import DashboardPage
from config.settings import DASHBOARD_URL


class TestDashboardValidScenarios:
    """Positive dashboard scenarios"""
    
    @pytest.mark.asyncio
    async def test_dashboard_welcome_message_visible(self, page):
        """Test that welcome message appears on dashboard"""
        dashboard = DashboardPage(page)
        await dashboard.navigate()
        welcome_text = await dashboard.get_welcome_text()
        assert "Welcome" in welcome_text, "Welcome message should be visible"
    
    @pytest.mark.asyncio
    async def test_user_can_logout(self, page):
        """Test logout functionality"""
        dashboard = DashboardPage(page)
        await dashboard.navigate()
        
        # Verify logout button is visible
        assert await dashboard.is_logout_visible(), "Logout button should be visible"
        
        # Perform logout
        await dashboard.logout()
        
        # Verify redirect to login page
        assert "login" in page.url.lower(), "Should redirect to login after logout"


class TestDashboardInvalidScenarios:
    """Negative dashboard scenarios"""
    
    @pytest.mark.asyncio
    async def test_dashboard_without_login_redirects(self, page):
        """Test that accessing dashboard without login redirects"""
        dashboard = DashboardPage(page)
        await dashboard.navigate()
        
        # Should not be on dashboard if not logged in
        assert "login" in page.url.lower(), "Should redirect to login if not authenticated"
```

### Step 2: Use Parametrization for Multiple Scenarios

Test multiple variations with `@pytest.mark.parametrize`:

```python
@pytest.mark.asyncio
@pytest.mark.parametrize("menu_item", [
    "Home",
    "Settings",
    "Reports",
    "Logout"
])
async def test_navigation_menu_items(self, page, menu_item):
    """Test all navigation menu items exist"""
    dashboard = DashboardPage(page)
    await dashboard.navigate()
    
    # Check each menu item
    selector = f"a:has-text('{menu_item}')"
    assert await page.is_visible(selector), f"Menu item '{menu_item}' should be visible"
```

## Common Page Object Methods

### Navigation
```python
async def navigate(self, url: str = None):
    """Navigate to page"""
    url = url or self.PAGE_URL
    await self.goto(url)
```

### Element Interaction
```python
async def click_element(self, selector: str):
    """Click an element"""
    await self.page.click(selector)

async def fill_input(self, selector: str, text: str):
    """Fill an input field"""
    await self.page.fill(selector, text)

async def submit_form(self, selector: str = "form"):
    """Submit a form"""
    await self.page.click(f"{selector} button[type='submit']")
```

### Element Verification
```python
async def is_element_visible(self, selector: str) -> bool:
    """Check if element is visible"""
    return await self.is_visible(selector)

async def get_element_text(self, selector: str) -> str:
    """Get element text content"""
    return await self.text_content(selector)

async def element_contains_text(self, selector: str, text: str) -> bool:
    """Check if element contains text"""
    content = await self.text_content(selector)
    return text in (content or "")
```

### Waiting
```python
async def wait_for_element(self, selector: str, timeout: int = 5000):
    """Wait for element to appear"""
    await self.page.wait_for_selector(selector, timeout=timeout)

async def wait_for_navigation(self):
    """Wait for page navigation to complete"""
    await self.page.wait_for_load_state("networkidle")
```

## Test Organization Best Practices

### 1. Group by Feature
```python
class TestLoginFeature:
    class TestValidScenarios:
        pass
    
    class TestInvalidScenarios:
        pass
```

### 2. Use Descriptive Names
```python
# Good
async def test_login_with_empty_password_fails(self, page):
    pass

# Avoid
async def test_login(self, page):
    pass
```

### 3. Use Docstrings
```python
async def test_login_with_valid_credentials(self, page):
    """Test that login succeeds with correct credentials (student/Password123)"""
    # Implementation
```

### 4. Arrange-Act-Assert Pattern
```python
async def test_something(self, page):
    # Arrange - setup
    page_obj = SomePage(page)
    await page_obj.navigate()
    
    # Act - perform action
    await page_obj.do_something()
    
    # Assert - verify result
    assert await page_obj.verify_state()
```

## Test Data Management

### Option 1: Centralized Config
```python
# config/settings.py
TEST_USERS = {
    "admin": {"username": "admin", "password": "admin123"},
    "user": {"username": "user", "password": "user123"}
}

# tests/test_login.py
@pytest.mark.parametrize("user_type", ["admin", "user"])
async def test_login_with_different_users(self, page, user_type):
    user = TEST_USERS[user_type]
    login_page = LoginPage(page)
    await login_page.submit(user["username"], user["password"])
```

### Option 2: Fixture-Based
```python
# tests/conftest.py
@pytest.fixture
def test_credentials():
    return {
        "username": "testuser",
        "password": "testpass123"
    }

# tests/test_login.py
async def test_login(self, page, test_credentials):
    login_page = LoginPage(page)
    await login_page.submit(test_credentials["username"], test_credentials["password"])
```

## Running New Tests

### Run all tests including new ones
```bash
python -m pytest tests/ -v
```

### Run specific test file
```bash
python -m pytest tests/test_dashboard.py -v
```

### Run specific test class
```bash
python -m pytest tests/test_dashboard.py::TestDashboardValidScenarios -v
```

### Run specific test method
```bash
python -m pytest tests/test_dashboard.py::TestDashboardValidScenarios::test_dashboard_welcome_message_visible -v
```

### Run with Allure reporting
```bash
python -m pytest tests/ -v --alluredir=allure-results
python generate_report.py
```

## Debugging Tips

### Print Page URL
```python
print(f"Current URL: {page.url}")
```

### Take Screenshot
```python
await page.screenshot(path="screenshot.png")
```

### Print Page Content
```python
content = await page.content()
print(content)
```

### Slow Down Execution (Headless)
```python
# In page object
await self.page.wait_for_timeout(2000)  # Wait 2 seconds
```

### Use Headed Mode for Debugging
```python
# config/settings.py
BROWSER_HEADLESS = False  # See browser during test
```

## Template for New Page Object

```python
from pages.base_page import BasePage
from config.settings import YOUR_PAGE_URL


class YourPageName(BasePage):
    # Selectors
    SELECTOR_NAME = "selector"
    
    # Navigation
    async def navigate(self):
        await self.goto(YOUR_PAGE_URL)
    
    # Actions
    async def perform_action(self):
        await self.page.click(self.SELECTOR_NAME)
    
    # Assertions
    async def verify_state(self) -> bool:
        return await self.is_visible(self.SELECTOR_NAME)
```

## Template for New Test

```python
import pytest
from pages.your_page import YourPageName
from config.settings import CREDENTIALS


class TestYourFeatureValid:
    """Positive test scenarios"""
    
    @pytest.mark.asyncio
    async def test_scenario_description(self, page):
        """Test that something works correctly"""
        # Arrange
        page_obj = YourPageName(page)
        await page_obj.navigate()
        
        # Act
        await page_obj.perform_action()
        
        # Assert
        assert await page_obj.verify_state()


class TestYourFeatureInvalid:
    """Negative test scenarios"""
    
    @pytest.mark.asyncio
    async def test_error_scenario(self, page):
        """Test that error handling works"""
        # Implementation
```

## Next Steps

- [View the Architecture guide](ARCHITECTURE.md)
- [Read Allure reporting guide](ALLURE.md)
- [Check Troubleshooting guide](TROUBLESHOOTING.md)
