"""API client for the JSONPlaceholder ``/users`` resource."""
import requests

from config import settings
from config.constants import ApiUrls


class UsersApi:
    """Thin ``requests`` wrapper for the users endpoints.

    Mirrors the Page Object idea: tests call intent methods (``get_user``)
    and never build URLs or deal with HTTP details themselves.
    """

    def get_user(self, user_id: int) -> requests.Response:
        """GET /users/{user_id} and return the raw response."""
        url = f"{ApiUrls.USERS}/{user_id}"
        return requests.get(url, timeout=settings.API_TIMEOUT_SECONDS)
