import pytest
from data.test_data import OrderTestData
from helpers.api_client import APIClient
from helpers.data_generator import DataGenerator

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def courier_data(api_client):
    courier_info = DataGenerator.register_new_courier_and_return_data(api_client)
    yield courier_info
    api_client.delete_courier(courier_info["id"])

@pytest.fixture
def courier_data_without_firstname(api_client):
    login = DataGenerator.generate_random_string()
    password = DataGenerator.generate_random_string()
    payload = {
        "login": login,
        "password": password}
    response = api_client.create_courier(payload)
    login_response = api_client.login_courier({
        "login": login,
        "password": password})
    courier_id = login_response.json()["id"]
    yield {
        "login": login,
        "password": password,
        "id": courier_id}
    
    api_client.delete_courier(courier_id)

@pytest.fixture
def order_track(api_client):
    order_data = OrderTestData.ORDER_DATA.copy()
    order_data["color"] = ["BLACK"]
    response = api_client.create_order(order_data)
    track_number = response.json()["track"]
    yield track_number
    
    api_client.cancel_order(track_number)