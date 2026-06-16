# Pytest Playwright Framework with Allure Reporting

Complete browser automation testing framework built with Pytest, Playwright, and Allure reporting.

## Quick Start

### Install dependencies

```bash
pip install -r requirements.txt
python -m playwright install
```

### Run tests

```bash
# Run all tests
python -m pytest tests/ -v --alluredir=allure-results

# Run specific test suites
python -m pytest tests/test_login_valid.py -v
python -m pytest tests/test_login_invalid.py -v

# Generate HTML report
python generate_report.py
```

Then open `allure-report.html` in your browser.

## Project Structure

```
AIAgentMCP/
├── config/
│   └── settings.py              # Configuration, URLs, credentials
├── pages/
│   ├── base_page.py             # Base page object with common methods
│   └── login_page.py            # Login page object
├── tests/
│   ├── conftest.py              # Pytest fixtures and configuration
│   ├── test_login_valid.py      # Positive test scenarios
│   └── test_login_invalid.py    # Negative test scenarios
├── docs/
│   ├── README.md                # This file
│   ├── SETUP.md                 # Detailed setup instructions
│   ├── ARCHITECTURE.md          # Framework architecture & POM
│   ├── EXTENDING.md             # How to add new pages and tests
│   ├── ALLURE.md                # Allure reporting guide
│   └── TROUBLESHOOTING.md       # Common issues and solutions
├── pytest.ini                   # Pytest configuration
├── requirements.txt             # Python dependencies
├── generate_report.py           # Utility to generate HTML reports
└── README.md                    # Root project overview
```

## Key Features

- **Page Object Model**: Encapsulated page interactions for maintainability
- **Async/Await**: Full async support with pytest-asyncio
- **Comprehensive Testing**: Valid and invalid scenario coverage
- **Allure Reporting**: Beautiful HTML reports with test metrics
- **Extensible Design**: Easy to add new pages and tests
- **Configuration Management**: Centralized settings and credentials

## Documentation

| File | Purpose |
|------|---------|
| [SETUP.md](docs/SETUP.md) | Detailed installation and environment setup |
| [ARCHITECTURE.md](docs/ARCHITECTURE.md) | Framework design, Page Object Model, and patterns |
| [EXTENDING.md](docs/EXTENDING.md) | Guide to add new pages, tests, and features |
| [ALLURE.md](docs/ALLURE.md) | Allure reporting setup and usage |
| [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) | Common issues and solutions |

## Test Suites

### Valid Login Scenarios (`tests/test_login_valid.py`)
- Login with correct credentials
- Success message verification

### Invalid Login Scenarios (`tests/test_login_invalid.py`)
- Empty credentials combinations
- Invalid username/password
- Form preservation after failed login

## Technology Stack

- **Playwright**: Cross-browser automation
- **Pytest**: Test framework and execution
- **Pytest-asyncio**: Async test support
- **Allure**: Advanced test reporting

## Running Tests with Reporting

### Generate Allure results

```bash
python -m pytest tests/ -v --alluredir=allure-results
```

### Generate HTML report

```bash
python generate_report.py
open allure-report.html
```

### For advanced Allure features

```bash
# Install Allure CLI
npm install -g allure-commandline
# Or download from: https://github.com/allure-framework/allure2/releases

# Serve interactive report
allure serve allure-results
```

## Configuration

Edit `config/settings.py` to change:
- Test URLs
- Credentials
- Browser headless mode

## Next Steps

- [Read the Architecture guide](docs/ARCHITECTURE.md)
- [Learn how to extend the framework](docs/EXTENDING.md)
- [View test execution with Allure](docs/ALLURE.md)
