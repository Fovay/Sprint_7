import allure

class TestGetOrdersList:
    @allure.title('Получение списка заказов')
    @allure.description('Проверка получения списка всех заказов')
    def test_get_orders_list_success(self, api_client):
        response = api_client.get_orders_list()
        
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
    
    @allure.title('Получение списка заказов с фильтрацией по станции')
    @allure.description('Проверка получения заказов с параметром nearestStation')
    def test_get_orders_list_with_station_filter(self, api_client):
        params = {"nearestStation": '["4"]'}
        response = api_client.get_orders_list(params=params)
        
        assert response.status_code == 200
        assert "orders" in response.json()
    
    @allure.title('Получение списка заказов с лимитом')
    @allure.description('Проверка получения заказов с ограничением количества')
    def test_get_orders_list_with_limit(self, api_client):
        params = {"limit": 5, "page": 0}
        response = api_client.get_orders_list(params=params)
        
        assert response.status_code == 200
        assert len(response.json()["orders"]) <= 5