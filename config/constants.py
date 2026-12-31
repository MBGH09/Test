"""Static values used by the page objects and tests."""
from config import settings


class Urls:
    """Application routes (UI)."""

    LOGIN = f"{settings.BASE_URL}/login"


class ApiUrls:
    """REST endpoints (JSONPlaceholder)."""

    USERS = f"{settings.API_BASE_URL}/users"


class Credentials:
    """Login data (defaults come from settings, so they can be overridden in .env)."""

    VALID_USERNAME = settings.USERNAME
    VALID_PASSWORD = settings.PASSWORD
    INVALID_PASSWORD = settings.INVALID_PASSWORD


class Messages:
    """Text the UI renders back to the user."""

    LOGIN_SUCCESS = "You logged into a secure area!"
    INVALID_PASSWORD = "Your password is invalid!"
    SECURE_PATH = "/secure"


class Limits:
    """Non-functional limits asserted by the tests."""

    MAX_RESPONSE_TIME_MS = 500
