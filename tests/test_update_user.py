import allure
import pytest
from api.user_api import UserAPI
from data.generators import UserGenerator
from data.data import ErrorMessages


@allure.feature("Изменение данных пользователя")
class TestUpdateUser:

    @allure.title("Успешное изменение email и имени с авторизацией")
    @pytest.mark.parametrize("field", ["email", "name"])
    def test_update_user_text_fields_authorized_success(self, create_user, field):
        new_value = f"updated_{UserGenerator.get_random_user()[field]}"
        
        response = UserAPI.update_user({field: new_value}, create_user["token"])

        assert response.status_code == 200
        assert response.json().get("success") is True
        
        expected_value = new_value.lower() if field == "email" else new_value
        assert response.json().get("user").get(field) == expected_value

    @allure.title("Успешное изменение пароля с авторизацией")
    def test_update_user_password_authorized_success(self, create_user):
        new_password = "new_super_secure_password123"
        response = UserAPI.update_user({"password": new_password}, create_user["token"])

        assert response.status_code == 200
        assert response.json().get("success") is True

    @allure.title("Ошибка изменения данных без авторизации")
    @pytest.mark.parametrize("field", ["email", "password", "name"])
    def test_update_user_unauthorized_fails(self, field):
        payload = {field: "some_new_test_value"}
        response = UserAPI.update_user(payload, token="")

        assert response.status_code == 401
        assert response.json().get("message") == ErrorMessages.NOT_AUTHORIZED