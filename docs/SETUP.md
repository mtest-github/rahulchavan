# Setup Instructions

Complete setup guide for the Pytest Playwright Framework.

## Prerequisites

- **Python 3.8+** (tested with 3.14)
- **pip** (Python package manager)
- **Git** (optional, for version control)

## Installation Steps

### 1. Install Python Dependencies

Navigate to the project directory and install required packages:

```bash
cd AIAgentMCP
pip install -r requirements.txt
```

This installs:
- `playwright`: Browser automation library
- `pytest`: Testing framework
- `pytest-asyncio`: Async test support
- `allure-pytest`: Test reporting plugin

### 2. Install Playwright Browsers

Playwright requires browser binaries for Chrome, Firefox, and Safari:

```bash
python -m playwright install
```

This downloads ~2GB of browser data (one-time setup).

### 3. Verify Installation

Run a quick test to verify everything works:

```bash
python -m pytest tests/test_login_valid.py::TestValidLoginScenarios::test_valid_login_with_correct_credentials -v
```

Expected output:
```
tests/test_login_valid.py::... PASSED
```

## Configuration

### Edit Test Credentials

Update `config/settings.py`:

```python
TEST_URL = "https://your-test-site.com/login"
VALID_USERNAME = "your-username"
VALID_PASSWORD = "your-password"
BROWSER_HEADLESS = False  # Set to True for CI/CD
```

### Browser Mode

- `BROWSER_HEADLESS = False`: Shows browser UI (useful for debugging)
- `BROWSER_HEADLESS = True`: Runs in background (useful for CI/CD)

## Running Tests

### Run all tests

```bash
python -m pytest tests/ -v
```

### Run specific test file

```bash
python -m pytest tests/test_login_valid.py -v
```

### Run with Allure reporting

```bash
python -m pytest tests/ -v --alluredir=allure-results
python generate_report.py
```

Then open `allure-report.html` in your browser.

### Run with different markers

```bash
# Run only valid login tests
python -m pytest tests/test_login_valid.py -v

# Run only invalid login tests
python -m pytest tests/test_login_invalid.py -v

# Run tests matching a pattern
python -m pytest tests/ -k "test_invalid_login_combinations" -v
```

## Troubleshooting

### "Command not found: python"

Use `python3` instead:
```bash
python3 -m pytest tests/ -v
```

### "ModuleNotFoundError: No module named 'playwright'"

Reinstall dependencies:
```bash
pip install --upgrade -r requirements.txt
```

### "playwright: command not found"

Install Playwright browsers:
```bash
python -m playwright install
```

### Async fixture errors

Ensure `pytest.ini` contains:
```ini
asyncio_mode = auto
```

## Environment Setup

### For Windows

```powershell
# Use Python
python -m pip install -r requirements.txt
python -m playwright install
```

### For macOS/Linux

```bash
# Use python3 if available
python3 -m pip install -r requirements.txt
python3 -m playwright install
```

## Virtual Environment (Optional)

Create an isolated Python environment:

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
python -m playwright install
```

## IDE Setup

### VS Code

1. Install Python extension by Microsoft
2. Select interpreter: Python 3.x (from venv if used)
3. Run tests: Right-click test file → Run with Python

### PyCharm

1. Open project settings → Python Interpreter
2. Add new interpreter → Existing Environment → Select venv/Scripts/python.exe
3. Configure test runner: Settings → Tools → Python Integrated Tools → Default test runner: pytest

## Next Steps

- [Read the Architecture guide](ARCHITECTURE.md) to understand the framework
- [Learn how to extend the framework](EXTENDING.md) to add new pages
- [View Allure reporting guide](ALLURE.md) for advanced reporting
