import allure
from api.order_api import OrderAPI
from data.data import ErrorMessages


@allure.feature("Получение заказов пользователя")
class TestGetOrders:

    @allure.title("Получение списка заказов авторизованным пользователем")
    def test_get_user_orders_authorized_success(self, create_user, valid_ingredient_hashes):
        OrderAPI.create_order({"ingredients": valid_ingredient_hashes}, create_user["token"])

        response = OrderAPI.get_orders(create_user["token"])

        assert response.status_code == 200
        assert response.json().get("success") is True
        assert isinstance(response.json().get("orders"), list)
        assert len(response.json().get("orders")) > 0

    @allure.title("Ошибка получения списка заказов неавторизованным пользователем")
    def test_get_user_orders_unauthorized_fails(self):
        response = OrderAPI.get_orders(token="")

        assert response.status_code == 401
        assert response.json().get("message") == ErrorMessages.NOT_AUTHORIZED