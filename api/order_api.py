import requests
import allure
from api.urls import Urls

class OrderAPI:
    @staticmethod
    @allure.step("Создание заказа")
    def create_order(payload, token=""):
        headers = {"Authorization": token} if token else {}
        return requests.post(Urls.ORDERS, json=payload, headers=headers)

    @staticmethod
    @allure.step("Получение заказов пользователя")
    def get_orders(token=""):
        headers = {"Authorization": token} if token else {}
        return requests.get(Urls.ORDERS, headers=headers)