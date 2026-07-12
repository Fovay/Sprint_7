import allure
import requests
from data.urls import URLs

class APIClient:  
    @allure.step('Создание курьера')
    def create_courier(self, payload):
        return requests.post(URLs.COURIER_URL, data=payload)
    
    @allure.step('Логин курьера')
    def login_courier(self, payload):
        return requests.post(URLs.COURIER_LOGIN_URL, data=payload)
    
    @allure.step('Удаление курьера')
    def delete_courier(self, courier_id):
        return requests.delete(f"{URLs.COURIER_URL}/{courier_id}")
    
    @allure.step('Создание заказа')
    def create_order(self, payload):
        return requests.post(URLs.ORDERS_URL, json=payload)
    
    @allure.step('Получение списка заказов')
    def get_orders_list(self, params=None):
        return requests.get(URLs.ORDERS_URL, params=params)
    
    @allure.step('Отмена заказа')
    def cancel_order(self, track_number):
        return requests.put(URLs.ORDERS_CANCEL_URL, params={'track': track_number})