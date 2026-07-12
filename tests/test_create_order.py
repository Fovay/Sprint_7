import allure
import pytest
from data.test_data import OrderTestData

class TestCreateOrder:
    @allure.title('Создание заказа с различными цветами')
    @allure.description('Проверка создания заказа с разными параметрами цвета')
    @pytest.mark.parametrize("color", OrderTestData.COLOR_PARAMS)
    def test_create_order_with_different_colors(self, api_client, color):
        order_data = OrderTestData.ORDER_DATA.copy()
        order_data["color"] = color
        response = api_client.create_order(order_data)

        assert response.status_code == 201
        assert "track" in response.json()
        api_client.cancel_order(response.json()["track"])