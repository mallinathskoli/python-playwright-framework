# SauceDemo Test Automation Framework

![Tests](https://github.com/mallinathskoli/python-playwright-framework/actions/workflows/tests.yml/badge.svg)

A UI test automation framework for [SauceDemo](https://www.saucedemo.com/), a practice e-commerce site. It is built with Python, Pytest and Playwright using the Page Object Model (POM), and runs locally, in Docker, on GitHub Actions and on Jenkins.

## Contents

- [Features](#features)
- [Technologies used](#technologies-used)
- [Project structure](#project-structure)
- [How the framework works](#how-the-framework-works)
- [Test coverage](#test-coverage)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running tests](#running-tests)
- [Reports](#reports)
- [Docker](#docker)
- [CI/CD](#cicd)
- [Adding a new test](#adding-a-new-test)
- [Troubleshooting](#troubleshooting)

## Features

- Page Object Model with locators and test data kept separate from tests
- Reusable Pytest fixtures for login and page objects
- Data-driven tests with `parametrize`
- `smoke` and `ui` markers
- Known application defects tracked with `xfail`
- HTML, Allure and JUnit reporting
- Docker, GitHub Actions and Jenkins support

## Technologies used

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| Playwright | Browser automation |
| Pytest | Test runner, fixtures, assertions |
| pytest-html | HTML report |
| allure-pytest | Allure report data |
| python-dotenv | Settings from `.env` |
| Docker | Containerised execution |
| GitHub Actions | Tests on every push and pull request |
| Jenkins | Parameterised pipeline |

## Project structure

```
python-playwright-framework/
├── .github/workflows/tests.yml   # GitHub Actions workflow
├── config/config.py              # Reads settings from environment / .env
├── locators/                     # Element locators, grouped by page
├── pages/                        # Page objects
│   ├── Base_page.py              # Navigation, title, URL
│   ├── Login_page.py
│   ├── Home_page.py              # Menu, dynamic catalog, products
│   ├── Inventory_page.py         # Product list, sorting, add/remove
│   ├── Product_page.py           # Product detail
│   ├── Cart_page.py
│   ├── Checkout_page.py
│   └── Menu.py                   # Side menu: logout, reset
├── testdata/                     # Users, products, error messages
├── tests/UI/                     # Test cases
├── conftest.py                   # Browser setup and shared fixtures
├── pytest.ini                    # Pytest options and markers
├── requirements.txt              # Python dependencies
├── Dockerfile
├── .dockerignore
└── Jenkinsfile
```

## How the framework works

1. `config/config.py` loads the application URL and expected values.
2. `conftest.py` starts a headless browser with a fresh context for each test.
3. Fixtures such as `inventory`, `home_page` and `checkout` log in as `standard_user` and provide page objects.
4. Tests call page object methods and check results with Playwright's `expect`.
5. Pytest writes the reports.

## Test coverage

68 test cases, 15 of them in the `smoke` set.

| File | Cases | What is checked |
|---|---|---|
| `test_login.py` | 7 | Valid login and invalid logins |
| `test_homepage.py` | 11 | Title, menu, dynamic catalog, About page, logout, opening products |
| `test_product_detail.py` | 18 | Details match the listing, product image, back navigation |
| `test_sorting.py` | 4 | Sort by name and price |
| `test_cart.py` | 7 | Add, remove, badge count, reset app state |
| `test_checkout.py` | 6 | Required fields, totals, order completion |
| `test_security.py` | 2 | No access after logout via Back button or direct URL |
| `test_special_users.py` | 13 | Locked out, problem, performance glitch and visual users |

## Installation

Prerequisites: Python 3.12 and Git.

```bash
git clone https://github.com/mallinathskoli/python-playwright-framework.git
cd python-playwright-framework

python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
playwright install chromium
```

## Configuration

Create a `.env` file in the project root. Do not put quotes around values, because Docker reads them as part of the value.

```ini
BASE_URL=https://www.saucedemo.com/
LOGIN_TITLE=Swag Labs
LOGGED_IN_TITLE=Products
ABOUT_URL=https://saucelabs.com/
BACK_URL=https://www.saucedemo.com/inventory.html
FIRSTNAME=Test
LASTNAME=User
POSTAL=400001
SUCC_STATE=Thank you for your order!
```

`BASE_URL` is required. The other values have defaults.

## Running tests

```bash
pytest                              # all tests
pytest -m smoke                     # smoke tests
pytest -m ui                        # all UI tests
pytest tests/UI/test_cart.py        # one file
pytest -k sort                      # tests matching a keyword
```

Choose a browser with the `BROWSER` variable (`chromium`, `firefox` or `webkit`):

```bash
playwright install firefox
BROWSER=firefox pytest -m smoke
```

Tests run headless. To watch the browser, change `headless=True` to `headless=False` in `conftest.py`.

## Reports

| Report | How to open |
|---|---|
| HTML | `reports/report.html` |
| Allure | `allure serve allure-results` (needs the Allure command line tool) |
| JUnit XML | Add `--junitxml=reports/junit.xml` to the `pytest` command |

## Docker

```bash
docker build -t saucedemo-tests .
docker run --rm --ipc=host --env-file .env -v "$PWD/reports:/app/reports" saucedemo-tests
```

Run only smoke tests:

```bash
docker run --rm --ipc=host --env-file .env saucedemo-tests pytest -m smoke
```

## CI/CD

**GitHub Actions** (`.github/workflows/tests.yml`) runs the suite on Chromium for every push and pull request, then uploads the reports as an artifact.

**Jenkins** (`Jenkinsfile`) has two parameters:

- `BROWSER`: `chromium`, `firefox` or `webkit`
- `SUITE`: `all`, `smoke` or `ui`

To set it up, create a Pipeline job, choose **Pipeline script from SCM**, and enter this repository's URL. The `Jenkinsfile` uses the macOS path to Python 3.12, so change that path on other machines.

## Adding a new test

1. Add the locator to the matching file in `locators/`.
2. Add an action method to the page object in `pages/`.
3. Add any test data to `testdata/`.
4. Write the test in `tests/UI/`, using the fixtures from `conftest.py`.
5. Mark it with `@pytest.mark.ui`, and `@pytest.mark.smoke` if it is critical.

## Troubleshooting

| Problem | Fix |
|---|---|
| `BASE_URL is missing` | Create the `.env` file |
| `Cannot navigate to invalid URL` in Docker | Remove quotes from `.env` |
| `Executable doesn't exist` | Run `playwright install <browser>` |

## Author

Mallinath, QA Engineer. [GitHub](https://github.com/mallinathskoli)
