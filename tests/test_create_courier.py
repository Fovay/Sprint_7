import allure
from helpers.data_generator import DataGenerator
from data.test_data import ResponseMessages

class TestCreateCourier:
    @allure.title('Создание курьера с валидными данными')
    @allure.description('Проверка успешного создания курьера')
    def test_create_courier_success(self, api_client):
        courier_data = DataGenerator.generate_courier_data()
        response = api_client.create_courier(courier_data)

        assert response.status_code == 201
        assert response.json() == ResponseMessages.COURIER_CREATED
        
        login_response = api_client.login_courier({
            "login": courier_data["login"],
            "password": courier_data["password"]})
        courier_id = login_response.json()["id"]
        api_client.delete_courier(courier_id)
    
    @allure.title('Создание двух одинаковых курьеров')
    @allure.description('Проверка ошибки при создании курьера с уже существующим логином')
    def test_create_courier_duplicate_login(self, api_client, courier_data):
        payload = DataGenerator.generate_courier_data()
        payload["login"] = courier_data["login"]
        
        response = api_client.create_courier(payload)
        
        assert response.status_code == 409
        assert ResponseMessages.LOGIN_ALREADY_USED in response.json()["message"]
    
    @allure.title('Создание курьера без логина')
    @allure.description('Проверка ошибки при отсутствии поля login')
    def test_create_courier_without_login(self, api_client):
        payload = {
            "password": DataGenerator.generate_random_string(),
            "firstName": DataGenerator.generate_random_string()}
        response = api_client.create_courier(payload)
        
        assert response.status_code == 400
        assert ResponseMessages.NOT_ENOUGH_DATA_FOR_CREATE in response.json()["message"]
    
    @allure.title('Создание курьера без пароля')
    @allure.description('Проверка ошибки при отсутствии поля password')
    def test_create_courier_without_password(self, api_client):
        payload = {
            "login": DataGenerator.generate_random_string(),
            "firstName": DataGenerator.generate_random_string()}
        response = api_client.create_courier(payload)
        
        assert response.status_code == 400
        assert ResponseMessages.NOT_ENOUGH_DATA_FOR_CREATE in response.json()["message"]
    
    @allure.title('Создание курьера без имени')
    @allure.description('Проверка что firstName необязательное поле')
    def test_create_courier_without_firstname(self, api_client):
        payload = {
            "login": DataGenerator.generate_random_string(),
            "password": DataGenerator.generate_random_string()}
        response = api_client.create_courier(payload)
        
        assert response.status_code == 201
        assert response.json() == ResponseMessages.COURIER_CREATED
        
        login_response = api_client.login_courier({
            "login": payload["login"],
            "password": payload["password"]})
        courier_id = login_response.json()["id"]
        api_client.delete_courier(courier_id)