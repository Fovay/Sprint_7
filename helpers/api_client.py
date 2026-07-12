import requests
from data.urls import URLs

class APIClient:
    def create_courier(self, payload):
        return requests.post(URLs.COURIER_URL, data=payload)
    
    def login_courier(self, payload):
        return requests.post(URLs.COURIER_LOGIN_URL, data=payload)
    
    def delete_courier(self, courier_id):
        return requests.delete(f"{URLs.COURIER_URL}/{courier_id}")
    
    def create_order(self, payload):
        return requests.post(URLs.ORDERS_URL, json=payload)
    
    def get_orders_list(self, params=None):
        return requests.get(URLs.ORDERS_URL, params=params)
    
    def cancel_order(self, track_number):
        return requests.put(URLs.ORDERS_CANCEL_URL, params={'track': track_number})