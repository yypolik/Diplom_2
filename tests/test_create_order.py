import allure
from api.order_api import OrderAPI
from data.data import IngredientsData, ErrorMessages


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Успешное создание заказа с ингредиентами (авторизованный юзер)")
    def test_create_order_authorized_success(self, create_user, valid_ingredient_hashes):
        payload = {"ingredients": valid_ingredient_hashes}
        response = OrderAPI.create_order(payload, create_user["token"])

        assert response.status_code == 200
        assert response.json().get("success") is True
        assert "order" in response.json()

    @allure.title("Успешное создание заказа с ингредиентами (неавторизованный юзер)")
    def test_create_order_unauthorized_success(self, valid_ingredient_hashes):
        payload = {"ingredients": valid_ingredient_hashes}
        response = OrderAPI.create_order(payload, token="")

        assert response.status_code == 200
        assert response.json().get("success") is True
        assert "order" in response.json()

    @allure.title("Ошибка при попытке создать заказ без ингредиентов")
    def test_create_order_empty_ingredients_fails(self, create_user):
        payload = {"ingredients": []}
        response = OrderAPI.create_order(payload, create_user["token"])

        assert response.status_code == 400
        assert response.json().get("message") == ErrorMessages.NO_INGREDIENTS

    @allure.title("Ошибка при создании заказа с неверным хешем ингредиента")
    def test_create_order_invalid_hash_fails(self, create_user):
        payload = {"ingredients": IngredientsData.INVALID_HASHES}
        response = OrderAPI.create_order(payload, create_user["token"])

        assert response.status_code == 500