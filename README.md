# Pytest Playwright Framework with Allure Reporting

Complete browser automation testing framework built with Pytest, Playwright, and Allure reporting.

## 📚 Documentation

All documentation is organized in the `docs/` folder:

- **[README.md](docs/README.md)** — Project overview and quick reference
- **[SETUP.md](docs/SETUP.md)** — Installation and environment setup
- **[ARCHITECTURE.md](docs/ARCHITECTURE.md)** — Framework design and Page Object Model
- **[EXTENDING.md](docs/EXTENDING.md)** — How to add new pages and tests
- **[ALLURE.md](docs/ALLURE.md)** — Test reporting with Allure
- **[TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)** — Common issues and solutions

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt
python -m playwright install

# Run tests with Allure reporting
python -m pytest tests/ -v --alluredir=allure-results

# Generate HTML report
python generate_report.py
```

Then open `allure-report.html` in your browser.

## 📁 Project Structure

```
AIAgentMCP/
├── docs/
│   ├── README.md              # Project overview
│   ├── SETUP.md               # Installation guide
│   ├── ARCHITECTURE.md        # Framework design
│   ├── EXTENDING.md           # Extension guide
│   ├── ALLURE.md              # Reporting guide
│   └── TROUBLESHOOTING.md     # Troubleshooting
├── config/
│   └── settings.py            # Configuration and credentials
├── pages/
│   ├── base_page.py           # Base page object
│   └── login_page.py          # Login page object
├── tests/
│   ├── conftest.py            # Pytest fixtures
│   ├── test_login_valid.py    # Valid login tests
│   └── test_login_invalid.py  # Invalid login tests
├── pytest.ini                 # Pytest configuration
├── requirements.txt           # Python dependencies
└── generate_report.py         # Report generator
```

## ✨ Features

- **Page Object Model**: Clean, maintainable test structure
- **Async/Await**: Non-blocking test execution
- **Comprehensive Testing**: Valid and invalid scenarios
- **Allure Reporting**: Beautiful HTML test reports
- **Extensible Design**: Easy to add new pages and tests
- **Centralized Configuration**: Manage URLs and credentials in one place

## 📊 Test Coverage

- **Valid Login**: 2 tests ✅
- **Invalid Login**: 8 tests ✅
- **Total**: 10 tests

## 🛠 Technology Stack

- **Playwright**: Cross-browser automation
- **Pytest**: Testing framework
- **Pytest-asyncio**: Async test support
- **Allure-pytest**: Test reporting

## 📖 Getting Started

1. [Read SETUP.md](docs/SETUP.md) for installation
2. [Read ARCHITECTURE.md](docs/ARCHITECTURE.md) to understand the design
3. [Read EXTENDING.md](docs/EXTENDING.md) to add new tests
4. [Read ALLURE.md](docs/ALLURE.md) for reporting

## ⚡ Common Commands

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_login_valid.py -v

# Run with Allure reporting
python -m pytest tests/ -v --alluredir=allure-results
python generate_report.py

# Serve interactive Allure report
allure serve allure-results
```

## 🐛 Need Help?

Check [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) for common issues and solutions.
