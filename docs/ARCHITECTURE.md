# Framework Architecture

Overview of the framework design and patterns used.

## Architecture Overview

```
┌─────────────────────────────────────────────────────┐
│                    Test Execution                    │
│                (pytest, conftest.py)                 │
└────────────────┬────────────────────────────────────┘
                 │
      ┌──────────┴──────────┐
      │                     │
┌─────▼──────────┐  ┌──────▼────────────┐
│   test_*.py    │  │  Page Objects     │
│  (Test Cases)  │  │  (LoginPage, etc) │
└────────────────┘  └──────┬────────────┘
                           │
                    ┌──────▼────────────┐
                    │   base_page.py    │
                    │  (BasePage Class) │
                    └──────┬────────────┘
                           │
                    ┌──────▼────────────┐
                    │   Playwright      │
                    │   (Browser Auto)  │
                    └───────────────────┘
```

## Design Patterns

### 1. Page Object Model (POM)

Each web page is represented as a class containing:
- **Selectors**: CSS/XPath for elements
- **Methods**: Actions like click, fill, submit
- **Assertions**: Verification methods

**Benefits:**
- Separation of test logic from page logic
- Easy maintenance when UI changes
- Reusable page objects across tests
- Clear, readable test code

**Example:**

```python
# pages/login_page.py
class LoginPage(BasePage):
    USERNAME_INPUT = "input[name='username']"
    PASSWORD_INPUT = "input[name='password']"
    SUBMIT_BUTTON = "button[id='submit']"
    
    async def submit(self, username: str, password: str):
        await self.page.fill(self.USERNAME_INPUT, username)
        await self.page.fill(self.PASSWORD_INPUT, password)
        await self.page.click(self.SUBMIT_BUTTON)
```

### 2. BasePage Inheritance

All page objects inherit from `BasePage`, which provides:
- Navigation methods: `goto(url)`
- Element visibility: `is_visible(selector)`
- Content retrieval: `text_content(selector)`

This reduces code duplication and ensures consistency.

### 3. Centralized Configuration

`config/settings.py` stores all configuration:
- URLs
- Credentials
- Browser options
- Timeouts

No hardcoded values in tests or page objects.

### 4. Async/Await Pattern

All tests and page methods use async/await:

```python
async def test_login(self, page):
    login_page = LoginPage(page)
    await login_page.navigate()
    await login_page.submit(username, password)
```

**Benefits:**
- Non-blocking execution
- Better performance for multiple async operations
- Natural Python async syntax

### 5. Fixtures for Setup/Teardown

`conftest.py` provides the `page` fixture:

```python
@pytest_asyncio.fixture
async def page():
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch(headless=BROWSER_HEADLESS)
        page = await browser.new_page()
        yield page
        await browser.close()
```

This ensures:
- Fresh browser for each test
- Proper cleanup after each test
- Shared fixture across all tests

## File Structure Explained

### `config/settings.py`

Stores configuration constants:
```python
TEST_URL = "https://practicetestautomation.com/practice-test-login/"
VALID_USERNAME = "student"
VALID_PASSWORD = "Password123"
BROWSER_HEADLESS = False
```

### `pages/base_page.py`

Base class with common page methods:
```python
class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
    
    async def goto(self, url: str) -> None:
        # Navigate to URL
    
    async def is_visible(self, selector: str) -> bool:
        # Check element visibility
```

### `pages/login_page.py`

Login page-specific implementation:
```python
class LoginPage(BasePage):
    # Selectors for this page
    USERNAME_INPUT = "input[name='username']"
    PASSWORD_INPUT = "input[name='password']"
    SUBMIT_BUTTON = "button[id='submit']"
    
    # Methods specific to login
    async def navigate(self) -> None:
    async def submit(self, username: str, password: str) -> None:
    async def is_success(self) -> bool:
```

### `tests/conftest.py`

Pytest configuration and shared fixtures:
```python
@pytest_asyncio.fixture
async def page():
    # Browser setup and teardown
```

### `tests/test_login_valid.py`

Positive test scenarios:
```python
class TestValidLoginScenarios:
    @pytest.mark.asyncio
    async def test_valid_login_with_correct_credentials(self, page):
        # Test implementation
```

### `tests/test_login_invalid.py`

Negative test scenarios:
```python
class TestInvalidLoginScenarios:
    @pytest.mark.asyncio
    async def test_invalid_login_combinations(self, page, username, password, case):
        # Parametrized test implementation
```

## Test Organization

### Test Classes

Tests are organized in classes for logical grouping:

```python
class TestValidLoginScenarios:
    """All valid/positive login tests"""

class TestInvalidLoginScenarios:
    """All invalid/negative login tests"""
```

### Test Methods

Each method tests a specific scenario:

```python
@pytest.mark.asyncio
async def test_valid_login_with_correct_credentials(self, page):
    # Arrange
    login_page = LoginPage(page)
    
    # Act
    await login_page.navigate()
    await login_page.submit(VALID_USERNAME, VALID_PASSWORD)
    
    # Assert
    assert await login_page.is_success()
```

## Async Test Execution

All tests run asynchronously with `pytest-asyncio`:

1. Each test is marked with `@pytest.mark.asyncio`
2. Tests use async/await syntax
3. Fixtures are async with `@pytest_asyncio.fixture`
4. `asyncio_mode = auto` in `pytest.ini` enables automatic mode

## Flow Diagram

```
Test Execution Flow:

1. conftest.py → Creates page fixture (browser launch)
   │
2. Test method → Instantiates page object (e.g., LoginPage)
   │
3. Page object → Calls methods (navigate, submit, etc.)
   │
4. BasePage → Executes low-level actions (fill, click, etc.)
   │
5. Playwright → Automates browser interactions
   │
6. Test assertion → Verifies expected behavior
   │
7. conftest.py → Cleanup (browser close)
```

## Error Handling

Tests check for:
1. **Element Presence**: Is the element visible/clickable?
2. **Text Content**: Does the page show expected text?
3. **Form Preservation**: Does form remain after errors?
4. **Navigation**: Is the user on the expected page?

## Performance Considerations

- **Headless Mode**: Set `BROWSER_HEADLESS = True` for faster tests
- **Parallel Execution**: Use `pytest-xdist` for parallel test runs
- **Timeouts**: Configure in Playwright if tests run slow

## Testing Best Practices

1. **One action per method**: Each page method does one thing
2. **Clear naming**: Method names describe what they do
3. **No test interdependencies**: Tests are independent
4. **Use fixtures**: Share setup code via fixtures
5. **Parametrize**: Test multiple scenarios in one test method

## Next Steps

- [Learn how to extend the framework](EXTENDING.md)
- [View Allure reporting guide](ALLURE.md)
