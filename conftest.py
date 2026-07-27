import pytest
import requests
from api.user_api import UserAPI
from api.urls import Urls
from data.generators import UserGenerator


@pytest.fixture(scope="function")
def cleanup_tokens():
    tokens = []
    yield tokens
    for token in tokens:
        if token:
            try:
                UserAPI.delete_user(token)
            except Exception:
                pass


@pytest.fixture(scope="function")
def create_user(cleanup_tokens):
    user_data = UserGenerator.get_random_user()
    response = UserAPI.create_user(user_data)
    token = response.json().get("accessToken")

    cleanup_tokens.append(token)

    return {
        "data": user_data,
        "token": token,
        "response": response
    }

@pytest.fixture(scope="session")
def valid_ingredient_hashes():
    response = requests.get(f"{Urls.BASE_URL}/api/ingredients")
    ingredients = response.json().get("data", [])
    return [ing.get("_id") for ing in ingredients[:2]]