"""BasePage: the shared parent of every page object."""
from playwright.sync_api import Page

from config import settings


class BasePage:
    """Holds the Playwright ``Page`` and the common navigation helper."""

    def __init__(self, page: Page):
        self.page = page
        self.page.set_default_timeout(settings.DEFAULT_TIMEOUT)

    def navigate(self, url: str) -> None:
        self.page.goto(url, wait_until="domcontentloaded")
