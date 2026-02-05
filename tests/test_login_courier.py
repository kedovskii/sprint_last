import allure
import pytest
from api.courier_api import CourierAPI
from helpers.courier_helpers import CourierHelper
from constants import STATUS_OK, STATUS_BAD_REQUEST, STATUS_NOT_FOUND


@allure.feature("Логин курьера")
class TestLoginCourier:
    """Тесты для проверки авторизации курьера"""
    
    @allure.title("Проверь1: Курьер может авторизоваться")
    @allure.description("Проверяем успешную авторизацию с валидными данными")
    def test_login_courier_success(self, courier_api, created_courier):
        """Тест успешной авторизации курьера"""
        credentials = {
            "login": created_courier["login"],
            "password": created_courier["password"]
        }
        
        response = courier_api.login_courier(credentials)
        
        # Проверь1: курьер может авторизоваться
        # Проверяем статус код
        assert response.status_code == STATUS_OK, \
            f"Ожидался статус {STATUS_OK}, получен {response.status_code}"
        
        # Проверь6: успешный запрос возвращает id
        # Проверяем, что в ответе есть id
        response_data = response.json()
        assert "id" in response_data, "В ответе отсутствует поле 'id'"
        assert isinstance(response_data["id"], int), "Поле 'id' должно быть числом"
        assert response_data["id"] > 0, "ID курьера должен быть положительным числом"
    
    @allure.title("Проверь2: Для авторизации нужно передать все обязательные поля")
    @allure.description("Проверяем, что без логина нельзя авторизоваться")
    def test_login_courier_without_login(self, courier_api, created_courier):
        """Тест авторизации без логина"""
        credentials = {
            "password": created_courier["password"]
        }
        
        response = courier_api.login_courier(credentials)
        
        # Проверяем, что получили ошибку
        assert response.status_code == STATUS_BAD_REQUEST, \
            f"Ожидался статус {STATUS_BAD_REQUEST}, получен {response.status_code}"
        
        # Проверяем наличие сообщения об ошибке
        response_data = response.json()
        assert "message" in response_data, "В ответе отсутствует поле 'message'"
    
    @allure.title("Проверь2: Для авторизации нужно передать все обязательные поля - пароль")
    @allure.description("Проверяем, что без пароля нельзя авторизоваться")
    def test_login_courier_without_password(self, courier_api, created_courier):
        """Тест авторизации без пароля"""
        credentials = {
            "login": created_courier["login"]
        }
        
        response = courier_api.login_courier(credentials)
        
        # Проверяем, что получили ошибку
        assert response.status_code == STATUS_BAD_REQUEST, \
            f"Ожидался статус {STATUS_BAD_REQUEST}, получен {response.status_code}"
        
        # Проверяем наличие сообщения об ошибке
        response_data = response.json()
        assert "message" in response_data, "В ответе отсутствует поле 'message'"
    
    @allure.title("Проверь3: Система вернёт ошибку, если неправильно указать логин")
    @allure.description("Проверяем обработку неверного логина")
    def test_login_courier_with_wrong_login(self, courier_api, created_courier):
        """Тест авторизации с неправильным логином"""
        credentials = {
            "login": "wrong_login_12345",
            "password": created_courier["password"]
        }
        
        response = courier_api.login_courier(credentials)
        
        # Проверяем, что получили ошибку 404
        assert response.status_code == STATUS_NOT_FOUND, \
            f"Ожидался статус {STATUS_NOT_FOUND}, получен {response.status_code}"
        
        # Проверяем наличие сообщения об ошибке
        response_data = response.json()
        assert "message" in response_data, "В ответе отсутствует поле 'message'"
    
    @allure.title("Проверь3: Система вернёт ошибку, если неправильно указать пароль")
    @allure.description("Проверяем обработку неверного пароля")
    def test_login_courier_with_wrong_password(self, courier_api, created_courier):
        """Тест авторизации с неправильным паролем"""
        credentials = {
            "login": created_courier["login"],
            "password": "wrong_password_12345"
        }
        
        response = courier_api.login_courier(credentials)
        
        # Проверяем, что получили ошибку 404
        assert response.status_code == STATUS_NOT_FOUND, \
            f"Ожидался статус {STATUS_NOT_FOUND}, получен {response.status_code}"
        
        # Проверяем наличие сообщения об ошибке
        response_data = response.json()
        assert "message" in response_data, "В ответе отсутствует поле 'message'"
    
    @allure.title("Проверь5: Если авторизоваться под несуществующим пользователем, запрос вернёт ошибку")
    @allure.description("Проверяем обработку авторизации несуществующего пользователя")
    def test_login_nonexistent_courier(self, courier_api, courier_helper):
        """Тест авторизации несуществующего курьера"""
        # Генерируем данные несуществующего курьера
        fake_courier = courier_helper.generate_courier_data()
        credentials = {
            "login": fake_courier["login"],
            "password": fake_courier["password"]
        }
        
        response = courier_api.login_courier(credentials)
        
        # Проверь5: если авторизоваться под несуществующим пользователем, запрос возвращает ошибку
        # Проверяем, что получили ошибку 404
        assert response.status_code == STATUS_NOT_FOUND, \
            f"Ожидался статус {STATUS_NOT_FOUND}, получен {response.status_code}"
        
        # Проверяем наличие сообщения об ошибке
        response_data = response.json()
        assert "message" in response_data, "В ответе отсутствует поле 'message'"
