"""Part 2 - API tests for JSONPlaceholder users (pytest + requests)."""
import pytest

from api.users_api import UsersApi
from config.constants import Limits


@pytest.mark.api
def test_get_user():
    """GET /users/1 returns 200 with username/email keys, in under 500 ms."""
    response = UsersApi().get_user(1)

    # 1. HTTP status
    assert response.status_code == 200, f"Expected status 200, got {response.status_code}"

    # 2. Required keys are present in the JSON body
    body = response.json()
    assert "username" in body, f"'username' key missing from response: {body}"
    assert "email" in body, f"'email' key missing from response: {body}"

    # 3. Response time is under 500 ms
    elapsed_ms = response.elapsed.total_seconds() * 1000
    assert elapsed_ms < Limits.MAX_RESPONSE_TIME_MS, (
        f"Response took {elapsed_ms:.0f} ms, limit is {Limits.MAX_RESPONSE_TIME_MS} ms"
    )
