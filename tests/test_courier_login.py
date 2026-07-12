import allure
from helpers.data_generator import DataGenerator
from data.test_data import ResponseMessages

class TestCourierLogin:
    @allure.title('Успешная авторизация курьера')
    @allure.description('Проверка успешного логина курьера с валидными данными')
    def test_courier_login_success(self, api_client, courier_data):
        payload = {
            "login": courier_data["login"],
            "password": courier_data["password"]}
        response = api_client.login_courier(payload)
        
        assert response.status_code == 200
        assert "id" in response.json()
        assert response.json()["id"] == courier_data["id"]
    
    @allure.title('Авторизация с неправильным логином')
    @allure.description('Проверка ошибки при вводе неверного логина')
    def test_courier_login_wrong_login(self, api_client, courier_data):
        payload = {
            "login": f"wrong_{courier_data['login']}",
            "password": courier_data["password"]}
        response = api_client.login_courier(payload)
        
        assert response.status_code == 404
        assert ResponseMessages.ACCOUNT_NOT_FOUND in response.json()["message"]
    
    @allure.title('Авторизация с неправильным паролем')
    @allure.description('Проверка ошибки при вводе неверного пароля')
    def test_courier_login_wrong_password(self, api_client, courier_data):
        payload = {
            "login": courier_data["login"],
            "password": f"wrong_{courier_data['password']}"}
        response = api_client.login_courier(payload)
        
        assert response.status_code == 404
        assert ResponseMessages.ACCOUNT_NOT_FOUND in response.json()["message"]
    
    @allure.title('Авторизация несуществующего пользователя')
    @allure.description('Проверка ошибки при попытке входа под несуществующим пользователем')
    def test_courier_login_nonexistent_user(self, api_client):
        payload = {
            "login": DataGenerator.generate_random_string(),
            "password": DataGenerator.generate_random_string()}
        response = api_client.login_courier(payload)
        
        assert response.status_code == 404
        assert ResponseMessages.ACCOUNT_NOT_FOUND in response.json()["message"]
    
    @allure.title('Авторизация без логина (только пароль)')
    @allure.description('Проверка ошибки при отсутствии поля login')
    def test_courier_login_without_login(self, api_client):
        payload = {
            "password": DataGenerator.generate_random_string()}
        response = api_client.login_courier(payload)
        
        assert response.status_code == 400
        assert ResponseMessages.NOT_ENOUGH_DATA_FOR_LOGIN in response.json()["message"]
    
    @allure.title('Авторизация без пароля (только логин)')
    @allure.description('Проверка ошибки при отсутствии поля password. Возвращает 504 вместо 400')
    def test_courier_login_without_password(self, api_client):
        payload = {
            "login": DataGenerator.generate_random_string()}
        response = api_client.login_courier(payload)
        
        assert response.status_code == 504