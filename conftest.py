import pytest
import time
from helpers.api_client import APIClient
from helpers.data_generator import DataGenerator

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def courier_data(api_client):
    courier_info = DataGenerator.register_new_courier_and_return_data(api_client)
    
    assert courier_info is not None
    
    yield courier_info
    api_client.delete_courier(courier_info["id"])


@pytest.fixture
def order_track(api_client):
    from data.test_data import OrderTestData
    order_data = OrderTestData.ORDER_DATA.copy()
    order_data["color"] = ["BLACK"]  
    response = api_client.create_order(order_data)
    
    assert response.status_code == 201
    
    track_number = response.json()["track"]
    yield track_number
    api_client.cancel_order(track_number)