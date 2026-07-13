import pytest
from data.test_data import OrderTestData
from helpers.api_client import APIClient
from helpers.data_generator import DataGenerator

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def courier_data(api_client):
    courier = DataGenerator.generate_courier_data()
    yield courier
    login_response = api_client.login_courier({
        "login": courier["login"],
        "password": courier["password"]})
    if login_response.status_code == 200:
        courier_id = login_response.json()["id"]
        api_client.delete_courier(courier_id)

@pytest.fixture
def courier_data_without_firstname(api_client):
    courier = {
        "login": DataGenerator.generate_random_string(),
        "password": DataGenerator.generate_random_string()}
    yield courier
    login_response = api_client.login_courier(courier)
    if login_response.status_code == 200:
        courier_id = login_response.json()["id"]
        api_client.delete_courier(courier_id)

@pytest.fixture
def order_track(api_client):
    order_data = OrderTestData.ORDER_DATA.copy()
    order_data["color"] = ["BLACK"]
    response = api_client.create_order(order_data)
    track_number = response.json()["track"]
    yield track_number
    api_client.cancel_order(track_number)