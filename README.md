# Demo App – UI & API Tests (Parts 1, 2 & 3)

Test automation for the login page of
[the-internet.herokuapp.com](https://the-internet.herokuapp.com/login) and the
users resource of [jsonplaceholder.typicode.com](https://jsonplaceholder.typicode.com/users/1),
built with **Python + Playwright + Pytest** (Page Object Model) for the UI and
**pytest + requests** for the API, with HTML + JSON reports and a GitHub
Actions CI workflow.

## Scenarios covered

### Part 1 – UI automation (POM + Playwright)

| Test | Input | Expected result |
|------|-------|-----------------|
| `test_login_with_valid_credentials` | `tomsmith` / `SuperSecretPassword!` | Redirect to `/secure`, success banner *"You logged into a secure area!"* visible |
| `test_login_with_invalid_password` | `tomsmith` / `WrongPassword!` | Stay on `/login`, error banner *"Your password is invalid!"* visible |

> A full-page screenshot is saved **automatically on any test failure** in
> `results/screenshots/<test_name>.png` (see `conftest.py`).

### Part 2 – API testing (pytest + requests)

| Test | Request | Expected result |
|------|---------|-----------------|
| `test_get_user` | `GET /users/1` | Status `200`, `username` and `email` keys present, response time `< 500 ms` |

## Project structure

```
├── tests/
│   ├── test_login.py      # Part 1 – UI tests: arrange / act / assert only
│   └── test_users_api.py  # Part 2 – API test
├── pages/
│   ├── base_page.py       # Shared parent: holds Page, timeout, navigation
│   └── login_page.py      # Locators + actions for the login screen
├── api/
│   └── users_api.py       # Thin requests client for /users (API "page object")
├── config/
│   ├── settings.py        # Env-driven configuration (.env)
│   └── constants.py       # URLs, credentials, expected messages, limits
├── .github/
│   └── workflows/
│       └── tests.yml      # Part 3 – GitHub Actions workflow (CI)
├── conftest.py            # Screenshot-on-failure hook + results folders
├── pytest.ini             # Pytest options, markers, HTML + JSON reports
├── requirements.txt
└── .env.example           # Copy to .env to override defaults (optional)
```

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
```

Copy `.env.example` to `.env` only if you want to override the defaults
(base URLs, credentials, timeouts).

## Run

```powershell
pytest                       # whole suite (UI + API), headless
pytest tests/test_login.py   # UI login tests only
pytest -m api                # API tests only
pytest -m smoke              # UI smoke tests only
pytest --headed              # watch the browser
```

## Reports & artifacts

After each run, generated automatically by the options in `pytest.ini`:

- `results/report.html` – self-contained HTML report (`pytest-html`), for humans
- `results/report.json` – machine-readable JSON report (`pytest-json-report`), for tools/CI
- `results/screenshots/` – screenshots of **failed** UI tests only

## CI – GitHub Actions

Workflow: `.github/workflows/tests.yml` (runs on `ubuntu-latest`).

**How it is triggered**

- `push` – automatically on every push (any branch)
- `pull_request` – automatically on every pull request
- `workflow_dispatch` – manually from the GitHub UI: **Actions → Tests → Run workflow**

**What the job does**

1. Checkout the repository.
2. Set up Python 3.12 with pip caching (`.github/workflows/tests.yml`).
3. `pip install -r requirements.txt`.
4. `python -m playwright install --with-deps chromium` – browser + OS libraries.
5. `pytest` – runs the UI + API suite headless, producing the HTML and JSON reports.
6. Uploads `results/` (`report.html`, `report.json`, failure screenshots) as the
   `test-reports` artifact, even when tests fail (`if: always()`), so failures can
   always be inspected from the workflow run page.

## Design choices

- **Page Object Model (UI)** – tests never contain locators; a UI change is a
  one-line fix inside `pages/login_page.py`.
- **API client mirrors the POM (API)** – `api/users_api.py` owns the endpoint
  and HTTP call; tests call `get_user(1)` and assert on the response.
- **Locators as `Locator` objects created in `__init__`** (Style 2) using
  user-facing selectors (`get_by_label`, `get_by_role`, `#flash`). Playwright
  locators are lazy and re-resolved on every action, so they stay valid after
  navigation, and tests read as plain English.
- **No hardcoded values in tests** – URLs, credentials, expected messages and
  limits live in `config/constants.py` and can be overridden via `.env`.
- **No `time.sleep`** – Playwright auto-waits for actionability, and
  `get_flash_message()` explicitly waits for the banner to be visible.
- **Response time** – measured with `requests`' built-in `response.elapsed`
  (no manual timers), with a request timeout so a hung call cannot block the
  suite.
- **Screenshot on failure** – implemented once in `conftest.py` via the
  `pytest_runtest_makereport` hook, so every current and future UI test benefits
  without duplicating code.
- **Reports on every run** – HTML for humans, JSON for tools, both enabled once
  in `pytest.ini`; no report code inside the tests.
- **CI mirrors local** – the workflow runs the same `pytest` command used
  locally, so there is one single way to run the suite.
