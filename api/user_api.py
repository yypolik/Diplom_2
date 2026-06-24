import requests
import allure
from api.urls import Urls

class UserAPI:
    @staticmethod
    @allure.step("Создание пользователя")
    def create_user(payload):
        return requests.post(Urls.REGISTER, json=payload)

    @staticmethod
    @allure.step("Логин пользователя")
    def login_user(payload):
        return requests.post(Urls.LOGIN, json=payload)

    @staticmethod
    @allure.step("Изменение данных пользователя")
    def update_user(payload, token=""):
        headers = {"Authorization": token} if token else {}
        return requests.patch(Urls.USER, json=payload, headers=headers)

    @staticmethod
    @allure.step("Удаление пользователя")
    def delete_user(token):
        headers = {"Authorization": token}
        return requests.delete(Urls.USER, headers=headers)