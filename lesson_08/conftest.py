import os
import pytest


@pytest.fixture
def base_url():
    return "https://ru.yougile.com/api-v2"


@pytest.fixture
def token():
    token = os.environ.get("YOUGILE_TOKEN")
    if not token:
        pytest.skip("Переменная окружения YOUGILE_TOKEN не задана")
    return token


@pytest.fixture
def headers(token):
    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
