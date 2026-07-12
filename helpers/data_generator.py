import random
import string

class DataGenerator:
    @staticmethod
    def generate_random_string(length=10):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for _ in range(length))
    
    @staticmethod
    def generate_courier_data():
        return {
            "login": DataGenerator.generate_random_string(10),
            "password": DataGenerator.generate_random_string(10),
            "firstName": DataGenerator.generate_random_string(10)}
    
    @staticmethod
    def register_new_courier_and_return_data(api_client):
        courier_data = DataGenerator.generate_courier_data()
        response = api_client.create_courier(courier_data)
        
        assert response.status_code == 201
        
        login_response = api_client.login_courier({
            "login": courier_data["login"],
            "password": courier_data["password"]})
        assert login_response.status_code == 200
        
        courier_id = login_response.json()["id"]
        return {
            "login": courier_data["login"],
            "password": courier_data["password"],
            "firstName": courier_data["firstName"],
            "id": courier_id}