import allure
from api.user_api import UserAPI
from data.generators import UserGenerator
from data.data import ErrorMessages


@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Успешный логин под существующим пользователем")
    def test_login_existing_user_success(self, create_user):
        payload = {
            "email": create_user["data"]["email"],
            "password": create_user["data"]["password"]
        }
        response = UserAPI.login_user(payload)

        assert response.status_code == 200
        assert response.json().get("success") is True
        assert "accessToken" in response.json()

    @allure.title("Ошибка логина с несуществующей парой логин/пароль")
    def test_login_invalid_credentials_fails(self):
        fake_payload = UserGenerator.get_random_user()
        response = UserAPI.login_user(fake_payload)

        assert response.status_code == 401
        assert response.json().get("message") == ErrorMessages.INVALID_AUTH