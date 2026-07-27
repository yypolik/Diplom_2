import allure
import pytest
from api.user_api import UserAPI
from data.generators import UserGenerator
from data.data import ErrorMessages


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Успешное создание уникального пользователя")
    def test_create_unique_user_success(self, cleanup_tokens):
        payload = UserGenerator.get_random_user()
        response = UserAPI.create_user(payload)

        cleanup_tokens.append(response.json().get("accessToken"))

        assert response.status_code == 200
        assert response.json().get("success") is True

    @allure.title("Ошибка при создании уже зарегистрированного пользователя")
    def test_create_existing_user_fails(self, create_user):
        existing_payload = create_user["data"]
        response = UserAPI.create_user(existing_payload)

        assert response.status_code == 403
        assert response.json().get("message") == ErrorMessages.USER_EXISTS

    @allure.title("Ошибка при создании пользователя без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field_fails(self, missing_field):
        payload = UserGenerator.get_random_user()
        payload[missing_field] = ""

        response = UserAPI.create_user(payload)

        assert response.status_code == 403
        assert response.json().get("message") == ErrorMessages.REQUIRED_FIELDS