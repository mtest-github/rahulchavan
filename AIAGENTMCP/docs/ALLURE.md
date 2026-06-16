# Allure Reporting Guide

Complete guide to setting up and using Allure for test reporting.

## Overview

Allure is an advanced test reporting framework that provides:
- Beautiful HTML dashboards
- Test execution timeline
- Test history and trends
- Test categorization (by feature, severity, etc.)
- Detailed failure information with logs

## Installation

### Step 1: Install Python Packages

Dependencies are in `requirements.txt`:

```bash
pip install -r requirements.txt
```

Includes:
- `allure-pytest`: Pytest plugin for Allure
- `allure-python-commons`: Common Allure utilities

### Step 2: Install Allure Command-Line (Optional)

For interactive report serving with `allure serve`:

**Option A: npm**
```bash
npm install -g allure-commandline
```

**Option B: Download**
Visit: https://github.com/allure-framework/allure2/releases
Download and add to PATH.

**Option C: Windows Package Manager**
```bash
choco install allure
```

## Configuration

### pytest.ini

Already configured with:

```ini
[pytest]
asyncio_mode = auto
addopts = --alluredir=allure-results
```

This automatically collects Allure results in `allure-results/` directory.

## Running Tests with Allure

### Generate Allure Results

```bash
python -m pytest tests/ -v --alluredir=allure-results
```

This creates JSON files in `allure-results/`:
```
allure-results/
├── <test-uuid>.json    # Individual test results
├── environment.json    # Test environment info
├── executor.json       # Executor information
└── history.json        # Test history
```

### Generate and View HTML Report

#### Option 1: Using generate_report.py (Recommended for Simple Reports)

```bash
python generate_report.py
```

Then open `allure-report.html` in your browser.

**Features:**
- Test summary (passed/failed/skipped)
- Test list with duration
- Clean, simple HTML

#### Option 2: Using Allure CLI (Full Features)

First ensure Allure CLI is installed:

```bash
allure serve allure-results
```

This:
1. Generates an interactive HTML report
2. Starts a local web server
3. Opens report in default browser (usually at `http://localhost:4040`)

**Features:**
- Interactive dashboard
- Test timeline visualization
- Test history trends
- Test categorization by feature/severity
- Advanced filtering
- Detailed failure information

#### Option 3: Generate Static HTML Report

```bash
allure generate allure-results -o allure-report --clean
```

Then open `allure-report/index.html` in your browser.

## Allure Report Features

### Dashboard
- Total tests, passed, failed, skipped count
- Pass rate percentage
- Test duration
- Recent test trends

### Behaviors
- Tests organized by feature and story
- Hierarchical view of test structure
- Easy navigation

### Timeline
- When each test started/ended
- Duration breakdown
- Parallel execution visualization

### Severity
- Tests categorized by priority level
- Filter by severity

### History
- Test execution trends over time
- Pass/fail rates
- Duration trends

### Failures
- Detailed failure messages
- Stack traces
- Screenshots (if captured)
- Logs

## Adding Metadata to Tests

### Test Titles and Descriptions

```python
import allure

@allure.title("Login with Valid Credentials")
@allure.description("Verify that login succeeds with student/Password123")
async def test_valid_login_with_correct_credentials(self, page):
    # Test implementation
```

### Features and Stories

```python
@allure.feature("Authentication")
@allure.story("Valid Login Scenarios")
async def test_valid_login_with_correct_credentials(self, page):
    # Test implementation
```

### Severity Levels

```python
from allure import severity_level

@allure.severity(severity_level.CRITICAL)
async def test_valid_login_with_correct_credentials(self, page):
    # Critical: Core functionality
    pass

@allure.severity(severity_level.NORMAL)
async def test_success_message_contains_expected_text(self, page):
    # Normal: Regular functionality
    pass

@allure.severity(severity_level.MINOR)
async def test_form_styling(self, page):
    # Minor: UI/UX enhancements
    pass
```

Available levels:
- `BLOCKER`: Test blocks other tests
- `CRITICAL`: Core functionality
- `MAJOR`: Important functionality
- `NORMAL`: Regular functionality
- `MINOR`: Non-critical features
- `TRIVIAL`: Cosmetic issues

### Steps in Tests

```python
@allure.feature("Login")
@allure.story("Valid Login")
async def test_login_flow(self, page):
    login_page = LoginPage(page)
    
    with allure.step("Navigate to login page"):
        await login_page.navigate()
    
    with allure.step("Enter credentials"):
        await login_page.submit("student", "Password123")
    
    with allure.step("Verify successful login"):
        assert await login_page.is_success()
```

### Attachments

```python
import allure

async def test_with_screenshot(self, page):
    # Take screenshot
    screenshot_bytes = await page.screenshot()
    allure.attach(
        screenshot_bytes,
        name="login_success",
        attachment_type=allure.attachment_type.PNG
    )
    
    # Attach text logs
    allure.attach(
        "Test executed successfully",
        name="execution_log",
        attachment_type=allure.attachment_type.TEXT
    )
```

## Complete Test Example with Metadata

```python
import allure
import pytest
from pages.login_page import LoginPage
from config.settings import VALID_PASSWORD, VALID_USERNAME


@allure.feature("Authentication")
@allure.story("Valid Login Scenarios")
class TestValidLoginScenarios:
    
    @pytest.mark.asyncio
    @allure.title("User can login with valid credentials")
    @allure.description("Verify login succeeds with student/Password123")
    @allure.severity(allure.severity_level.CRITICAL)
    async def test_valid_login_with_correct_credentials(self, page):
        """Positive scenario: valid credentials should log in successfully."""
        login_page = LoginPage(page)
        
        with allure.step("Navigate to login page"):
            await login_page.navigate()
        
        with allure.step("Enter credentials"):
            await login_page.submit(VALID_USERNAME, VALID_PASSWORD)
        
        with allure.step("Verify success message appears"):
            assert await login_page.is_success()
        
        with allure.step("Capture success state"):
            screenshot = await page.screenshot()
            allure.attach(screenshot, "success_page", allure.attachment_type.PNG)
```

## Report Files and Directories

```
AIAgentMCP/
├── allure-results/          # Collected test results (JSON)
├── allure-report/           # Generated static report (if using CLI)
├── allure-report.html       # Generated simple HTML report
├── generate_report.py       # Script to generate simple HTML
└── pytest.ini               # Pytest config for Allure
```

## CI/CD Integration

### GitHub Actions Example

```yaml
name: Tests with Allure

on: [push]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.10'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        python -m playwright install
    
    - name: Run tests
      run: python -m pytest tests/ --alluredir=allure-results
    
    - name: Generate report
      if: always()
      run: python generate_report.py
    
    - name: Upload report
      uses: actions/upload-artifact@v2
      if: always()
      with:
        name: allure-report
        path: allure-report.html
```

## Troubleshooting

### "allure: command not found"

Install Allure CLI:
```bash
npm install -g allure-commandline
# Or download from GitHub releases
```

### "No results found in allure-results"

Ensure:
1. Tests ran successfully: `python -m pytest tests/ -v --alluredir=allure-results`
2. `allure-results/` directory exists and contains JSON files
3. `pytest.ini` has correct configuration

### Report shows no tests

Check:
1. Tests were collected: `python -m pytest tests/ --collect-only`
2. `--alluredir=allure-results` flag was used
3. JSON files are in `allure-results/` directory

### Can't open report in browser

Ensure:
- Report file exists: `allure-report.html` or `allure-report/index.html`
- Use `file://` protocol: `file:///path/to/allure-report.html`
- Or use `allure serve allure-results` for local server

## Advanced Configuration

### Custom Environment Info

Create `allure-results/environment.json`:

```json
{
  "Browser": "Chromium",
  "OS": "Windows 10",
  "Python": "3.14",
  "Test Environment": "Staging"
}
```

### Custom Executor Info

Create `allure-results/executor.json`:

```json
{
  "name": "CI Server",
  "type": "jenkins",
  "url": "http://jenkins.example.com"
}
```

## Best Practices

1. **Use meaningful titles**: Describe what the test verifies
2. **Add descriptions**: Explain why the test is important
3. **Mark severity**: Help prioritize test failures
4. **Add steps**: Make test flow clear in report
5. **Capture screenshots**: On failures for debugging
6. **Tag features**: Organize tests by feature area
7. **Clean up results**: Remove old `allure-results/` between runs

## Commands Reference

| Command | Purpose |
|---------|---------|
| `pytest tests/ --alluredir=allure-results` | Collect test results |
| `python generate_report.py` | Generate simple HTML report |
| `allure serve allure-results` | Serve interactive report |
| `allure generate allure-results -o allure-report --clean` | Generate static report |
| `allure report clean` | Clean generated reports |

## Next Steps

- [View Architecture guide](ARCHITECTURE.md)
- [Learn how to extend the framework](EXTENDING.md)
- [Check Troubleshooting guide](TROUBLESHOOTING.md)
