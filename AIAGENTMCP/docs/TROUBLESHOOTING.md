# Troubleshooting Guide

Common issues and their solutions.

## Installation Issues

### Issue: "Python: command not found"

**Solution:** Use `python3` instead:
```bash
python3 -m pip install -r requirements.txt
python3 -m pytest tests/ -v
```

Or set up an alias:
```bash
alias python=python3
```

### Issue: "ModuleNotFoundError: No module named 'playwright'"

**Solution:** Reinstall dependencies:
```bash
pip install --upgrade -r requirements.txt
```

Or install specific package:
```bash
pip install playwright
```

### Issue: "Playwright browsers not found"

**Solution:** Install Playwright browsers:
```bash
python -m playwright install
```

This downloads ~2GB of browser data. If it fails, try:
```bash
python -m playwright install --with-deps
```

### Issue: "Permission denied" on macOS/Linux

**Solution:** Use `--user` flag:
```bash
pip install --user -r requirements.txt
```

Or use virtual environment:
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Configuration Issues

### Issue: "asyncio_mode = auto" not recognized

**Solution:** Ensure `pytest.ini` has correct syntax:
```ini
[pytest]
asyncio_mode = auto
addopts = --alluredir=allure-results
```

And install `pytest-asyncio`:
```bash
pip install pytest-asyncio
```

### Issue: Test URL not accessible

**Solution:** Check in `config/settings.py`:
```python
# Verify URL is correct
TEST_URL = "https://practicetestautomation.com/practice-test-login/"

# Test network connection
curl https://practicetestautomation.com/practice-test-login/
```

### Issue: Credentials don't work

**Solution:** Update in `config/settings.py`:
```python
VALID_USERNAME = "student"      # Correct username
VALID_PASSWORD = "Password123"  # Correct password
```

## Test Execution Issues

### Issue: "asyncio fixture error" or "async fixture sync test"

**Solution:** Ensure test method is async:
```python
# Wrong
def test_something(self, page):
    pass

# Correct
@pytest.mark.asyncio
async def test_something(self, page):
    pass
```

And `conftest.py` uses `@pytest_asyncio.fixture`:
```python
@pytest_asyncio.fixture
async def page():
    # fixture code
```

### Issue: "Test timeout" or "Browser hangs"

**Solution:** Add explicit waits:
```python
# Wait for element
await page.wait_for_selector("selector", timeout=5000)

# Wait for network idle
await page.wait_for_load_state("networkidle")

# Wait for specific time
await page.wait_for_timeout(2000)
```

Or increase timeout in `pytest.ini`:
```ini
[pytest]
timeout = 60
asyncio_mode = auto
```

### Issue: "ElementNotFound" or "Selector not found"

**Solution:** Check selector is correct:
```python
# Bad selector
SUBMIT_BUTTON = "button#submit"

# Better - use more specific
SUBMIT_BUTTON = "button[id='submit']"

# Test selector in browser console
document.querySelector("button[id='submit']")
```

Or wait for element:
```python
await page.wait_for_selector(self.SUBMIT_BUTTON)
```

### Issue: "Connection refused" or "Browser crash"

**Solution:** Ensure browser is installed:
```bash
python -m playwright install chromium
```

Or launch with different options:
```python
# In conftest.py
browser = await playwright.chromium.launch(
    headless=True,
    args=['--disable-blink-features=AutomationControlled']
)
```

## Debugging Issues

### Issue: Can't see what's happening in test

**Solution:** Set headless mode to False:
```python
# config/settings.py
BROWSER_HEADLESS = False
```

Or add debug output:
```python
@pytest.mark.asyncio
async def test_something(self, page):
    print(f"Current URL: {page.url}")
    print(f"Page title: {await page.title()}")
    await page.screenshot(path="debug.png")
```

### Issue: Test passes locally but fails in CI/CD

**Solution:** Check environment differences:
```python
# Add environment logging
import os
import platform

@pytest.fixture
def log_environment():
    print(f"OS: {platform.system()}")
    print(f"Python: {platform.python_version()}")
    print(f"CI: {os.getenv('CI', 'No')}")
```

### Issue: Flaky tests (sometimes pass, sometimes fail)

**Solution:** Add explicit waits:
```python
# Bad - may be too fast
await page.fill("input", "text")
await page.click("button")

# Better - wait for element
await page.wait_for_selector("input[name='username']")
await page.fill("input[name='username']", "text")
await page.wait_for_selector("button[id='submit']")
await page.click("button[id='submit']")
await page.wait_for_load_state("networkidle")
```

## Allure Issues

### Issue: "allure: command not found"

**Solution:** Install Allure CLI:
```bash
# Option 1: npm
npm install -g allure-commandline

# Option 2: Download from GitHub
# https://github.com/allure-framework/allure2/releases
# Add to PATH

# Option 3: Chocolatey (Windows)
choco install allure
```

### Issue: "No results found in allure-results"

**Solution:** Check test execution:
```bash
# 1. Verify tests run
python -m pytest tests/ -v

# 2. Verify Allure results are collected
python -m pytest tests/ --alluredir=allure-results

# 3. Check allure-results directory exists
ls allure-results/  # or dir allure-results (Windows)

# 4. Verify JSON files are created
ls allure-results/*.json
```

### Issue: Report shows "No tests found"

**Solution:** Verify report generation:
```bash
# Using generate_report.py
python generate_report.py

# Using Allure CLI
allure generate allure-results -o allure-report --clean
allure open allure-report

# Check pytest.ini
cat pytest.ini  # or type pytest.ini (Windows)
```

### Issue: Can't open Allure report in browser

**Solution:** Use correct path:
```bash
# Using generated HTML
file:///path/to/allure-report.html

# Using Allure server
allure serve allure-results
# Opens at http://localhost:4040

# Check file exists
ls -la allure-report.html  # or dir allure-report.html (Windows)
```

## Page Object Issues

### Issue: "page has no attribute" or Selector error

**Solution:** Check page object definition:
```python
# pages/login_page.py
class LoginPage(BasePage):
    # Selector must be defined
    USERNAME_INPUT = "input[name='username']"  # Add this
    
    async def submit(self, username: str, password: str):
        # Now this works
        await self.page.fill(self.USERNAME_INPUT, username)
```

### Issue: "self.page is None" in page object

**Solution:** Ensure page object is initialized:
```python
# Correct
login_page = LoginPage(page)
await login_page.navigate()

# Wrong
login_page = LoginPage()  # page not passed
await login_page.navigate()  # Error!
```

### Issue: Page object methods are slow

**Solution:** Reduce waits:
```python
# Bad - waits for every state
async def submit(self):
    await self.page.wait_for_load_state("load")
    await self.page.fill(...)
    await self.page.wait_for_load_state("load")
    await self.page.click(...)
    await self.page.wait_for_load_state("load")

# Better - wait only when needed
async def submit(self):
    await self.page.fill(...)
    await self.page.click(...)
    await self.page.wait_for_load_state("networkidle")  # Once at end
```

## Performance Issues

### Issue: Tests run too slowly

**Solution:** Optimize configuration:
```python
# config/settings.py
BROWSER_HEADLESS = True  # Much faster than headed

# conftest.py
browser = await playwright.chromium.launch(
    headless=True,
    args=[
        '--disable-dev-shm-usage',  # For limited memory
        '--disable-gpu'             # Disable GPU
    ]
)
```

### Issue: High memory usage

**Solution:** Close browsers properly:
```python
# conftest.py - ensure cleanup
@pytest_asyncio.fixture
async def page():
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        page = await browser.new_page()
        yield page
        await browser.close()  # Must close
        await playwright.stop()  # Must stop
```

## Getting Help

### Check Test Details
```bash
# Run with verbose output
python -m pytest tests/ -v -s

# Run with full traceback
python -m pytest tests/ -vv --tb=long

# Run single test
python -m pytest tests/test_login_valid.py::TestValidLoginScenarios::test_valid_login_with_correct_credentials -v
```

### Check Framework Status
```bash
# Verify installation
python -m pytest --version
python -m playwright --help

# Check imports
python -c "import pytest; print(pytest.__version__)"
python -c "import playwright; print(playwright.__version__)"
```

### Enable Debug Logging
```python
# In test or conftest.py
import logging
logging.basicConfig(level=logging.DEBUG)

# Or set environment variable
export DEBUG=1
pytest tests/
```

## Common Error Messages

| Error | Cause | Solution |
|-------|-------|----------|
| `ModuleNotFoundError: No module named 'pytest'` | pytest not installed | `pip install pytest` |
| `ModuleNotFoundError: No module named 'playwright'` | playwright not installed | `pip install playwright` |
| `asyncio.TimeoutError` | Test took too long | Add waits, increase timeout |
| `ElementNotFound` | Selector doesn't exist | Check selector, wait for element |
| `TimeoutError: Target page, context or browser has been closed` | Browser closed early | Ensure fixtures are proper |
| `ConnectionError` | Can't reach URL | Check network, verify URL |
| `Permission denied` | Can't access files | Check file permissions |

## Still Having Issues?

1. **Check logs**: Look at test output for error messages
2. **Simplify**: Run single test to isolate issue
3. **Debug**: Add print statements and screenshots
4. **Check docs**: Review [Architecture](ARCHITECTURE.md) and [Extending](EXTENDING.md) guides
5. **Clean install**: Remove and reinstall dependencies
6. **Check versions**: Ensure compatible package versions

## Next Steps

- [View Setup guide](SETUP.md) for installation help
- [Read Architecture guide](ARCHITECTURE.md) to understand framework
- [Check Allure guide](ALLURE.md) for reporting issues
