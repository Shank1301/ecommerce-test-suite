# 🛒 E-Commerce Automation Test Suite

![Tests](https://github.com/Shank1301/ecommerce-test-suite/actions/workflows/tests.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Playwright](https://img.shields.io/badge/Playwright-latest-green)
![Allure](https://img.shields.io/badge/Reports-Allure-orange)

Full **Page Object Model** automation framework using **Playwright + Python**,
targeting [SauceDemo](https://www.saucedemo.com) — covering login, products, cart, and checkout flows.

---

## 📁 Project Structure

```
ecommerce-test-suite/
├── src/
│   └── pages/           # Page Object Model classes
│       ├── base_page.py
│       ├── login_page.py
│       ├── inventory_page.py
│       ├── cart_page.py
│       └── checkout_page.py
├── tests/
│   └── e2e/             # End-to-end test specs
│       ├── test_login.py
│       ├── test_inventory.py
│       ├── test_cart.py
│       └── test_checkout.py
├── .github/
│   └── workflows/
│       └── tests.yml    # GitHub Actions CI
├── .env                 # Environment variables (not committed)
├── conftest.py          # Shared fixtures
├── pyproject.toml       # Pytest + Playwright config
└── requirements.txt     # Dependencies
```

---

## ⚙️ Local Setup (Windows)

```bash
# 1. Clone the repo
git clone https://github.com/Shank1301/ecommerce-test-suite.git
cd ecommerce-test-suite

# 2. Create virtual environment
python -m venv .venv
.venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Install Playwright browsers
playwright install --with-deps

# 5. Run all tests
pytest
```

---

## ▶️ Run Commands

| Command | Description |
|--------|-------------|
| `pytest` | Run all tests |
| `pytest tests/e2e/test_login.py` | Run login tests only |
| `pytest --headed` | Watch browser live |
| `pytest --browser firefox` | Use Firefox |
| `pytest -n auto` | Run in parallel |
| `allure serve allure-results` | Open HTML report |

---

## 📊 Allure Report

```bash
pytest
allure serve allure-results
```

---

## 🔁 CI / GitHub Actions

Push to `main` or open a PR — tests run automatically.
View results under the **Actions** tab on GitHub.

---
## Test Results

✅ **18/18 tests passing**

| Suite | Tests | Coverage |
|---|---|---|
| Login | 4 | Valid login, invalid password, empty fields, locked user |
| Products | 5 | Listing, add to cart, sort by price (asc/desc) |
| Cart | 4 | View items, remove items, continue shopping, checkout |
| Checkout | 5 | Full purchase flow, validation, cancel, order total |
