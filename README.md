# Parabank Automated Test Suite (Playwright + Python)


---

## Key Features

* **Page Object Model (POM):** Clean separation between test logic and UI elements for high maintainability.
* **Pytest Integration:** Clean assertions, modular fixtures, and easy test execution.

---

## Project Structure

```text
Playwright/
├── pages/                  # Page Object classes (locators & actions)
│   ├── login_page.py
│   └── account_page.py
├── tests/                  # Test scripts & assertions
│   └── test_parabank.py
├── .gitignore              # Files/folders excluded from version control
├── pytest.ini              # Pytest configuration settings
└── README.md               # Project documentation