"""Part 1 - UI tests for the login page (POM + Playwright)."""
import pytest

from config.constants import Credentials, Messages
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_login_with_valid_credentials(page):
    """Valid credentials must open the secure area and show the success banner."""
    login_page = LoginPage(page)

    login_page.load()
    login_page.login(Credentials.VALID_USERNAME, Credentials.VALID_PASSWORD)

    assert login_page.is_logged_in(), (
        f"Expected URL to contain '{Messages.SECURE_PATH}', got '{page.url}'"
    )
    message = login_page.get_flash_message()
    assert Messages.LOGIN_SUCCESS in message, f"Unexpected banner: {message!r}"


@pytest.mark.smoke
def test_login_with_invalid_password(page):
    """A wrong password must show the error banner and keep the user on /login.

    If any assertion below fails, conftest.py automatically saves a
    full-page screenshot to ``results/screenshots/<test_name>.png``.
    """
    login_page = LoginPage(page)

    login_page.load()
    login_page.login(Credentials.VALID_USERNAME, Credentials.INVALID_PASSWORD)

    message = login_page.get_flash_message()
    assert Messages.INVALID_PASSWORD in message, f"Unexpected banner: {message!r}"
    assert not login_page.is_logged_in(), (
        "User must not reach the secure area with a wrong password"
    )
