"""
Global pytest configuration.

- Creates the artifact directories before the run starts.
- Automatically saves a full-page screenshot whenever a test fails
  (``results/screenshots/<test_name>.png``).
"""
import os

import pytest

from config import settings


def pytest_configure(config):
    """Create the results directories before any test runs."""
    os.makedirs(settings.SCREENSHOTS_DIR, exist_ok=True)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """On a failed test body (call phase), capture a screenshot of the page."""
    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or not report.failed:
        return

    page = item.funcargs.get("page")
    if page is None:
        return

    os.makedirs(settings.SCREENSHOTS_DIR, exist_ok=True)
    path = os.path.join(settings.SCREENSHOTS_DIR, f"{item.name}.png")
    try:
        page.screenshot(path=path, full_page=True)
    except Exception:
        # Never let a screenshot problem hide the real test failure.
        pass
