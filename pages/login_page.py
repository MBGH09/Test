"""Login page object for https://the-internet.herokuapp.com/login."""
from playwright.sync_api import Locator, Page

from config.constants import Messages, Urls
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Locators and user actions for the login screen.

    Locators are created once in ``__init__`` as Playwright ``Locator``
    objects. They are lazy: Playwright re-resolves them on every action, so
    they keep working even after the page navigates (e.g. to ``/secure``).
    """

    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input: Locator = page.get_by_label("Username")
        self.password_input: Locator = page.get_by_label("Password")
        self.login_button: Locator = page.get_by_role("button", name="Login")
        self.flash_message: Locator = page.locator("#flash")

    # --- actions ------------------------------------------------------------
    def load(self) -> None:
        """Open the login page."""
        self.navigate(Urls.LOGIN)

    def login(self, username: str, password: str) -> None:
        """Fill the credentials and submit the form."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    # --- observations -------------------------------------------------------
    def get_flash_message(self) -> str:
        """Wait for the success/error banner to be visible and return its text."""
        self.flash_message.wait_for(state="visible")
        return self.flash_message.inner_text()

    def is_logged_in(self) -> bool:
        """True when the browser is on the secure area (successful login)."""
        return Messages.SECURE_PATH in self.page.url
