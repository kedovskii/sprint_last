import allure
import pytest
from api.courier_api import CourierAPI
from helpers.courier_helpers import CourierHelper
from constants import STATUS_CREATED, STATUS_BAD_REQUEST, STATUS_CONFLICT


@allure.feature("Создание курьера")
class TestCreateCourier:
    """Тесты для проверки создания курьера"""
    
    @allure.title("Проверь1: Курьера можно создать")
    @allure.description("Проверяем успешное создание курьера с валидными данными")
    def test_create_courier_success(self, courier_api, courier_helper):
        """Тест создания курьера с валидными данными"""
        courier_data = courier_helper.generate_courier_data()
        response = courier_api.create_courier(courier_data)
        
        # Проверь4: запрос возвращает правильный код ответа 
        # Проверяем статус код
        assert response.status_code == STATUS_CREATED, \
            f"Ожидался статус {STATUS_CREATED}, получен {response.status_code}"
        
        # Проверь5: успешный запрос возвращает {"ok":true}
        # Проверяем тело ответа
        response_data = response.json()
        assert response_data.get("ok") is True, \
            f"Ожидалось 'ok': true, получено {response_data}"
        
        # Cleanup: удаляем созданного курьера
        login_response = courier_api.login_courier({
            "login": courier_data["login"],
            "password": courier_data["password"]
        })
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            if courier_id:
                courier_api.delete_courier(courier_id)
    
    @allure.title("Проверь2: Нельзя создать двух одинаковых курьеров")
    @allure.description("Проверяем, что нельзя создать курьера с уже существующим логином")
    def test_create_duplicate_courier(self, courier_api, created_courier):
        """Тест создания дубликата курьера"""
        # created_courier - это фикстура, которая УЖЕ создала первого курьера
        # Пытаемся создать второго курьера с теми же данными (дубликат)
        response = courier_api.create_courier(created_courier)
        
        # Проверь2: нельзя создать двух одинаковых курьеров
        # Проверь7: если создать пользователя с логином, который уже есть, возвращается ошибка
        # Проверяем, что получили ошибку
        assert response.status_code == STATUS_CONFLICT, \
            f"Ожидался статус {STATUS_CONFLICT}, получен {response.status_code}"
        
        # Проверяем текст ошибки
        response_data = response.json()
        assert "message" in response_data, "В ответе отсутствует поле 'message'"
    
    @allure.title("Проверь3: Для создания курьера нужны все обязательные поля")
    @allure.description("Проверяем, что без логина нельзя создать курьера")
    def test_create_courier_without_login(self, courier_api, courier_helper):
        """Тест создания курьера без логина"""
        courier_data = courier_helper.generate_courier_data()
        del courier_data["login"]  # Удаляем обязательное поле
        
        response = courier_api.create_courier(courier_data)
        
        # Проверяем, что получили ошибку
        assert response.status_code == STATUS_BAD_REQUEST, \
            f"Ожидался статус {STATUS_BAD_REQUEST}, получен {response.status_code}"
        
        # Проверяем наличие сообщения об ошибке
        response_data = response.json()
        assert "message" in response_data, "В ответе отсутствует поле 'message'"
    
    @allure.title("Проверь3: Для создания курьера нужны все обязательные поля - пароль")
    @allure.description("Проверяем, что без пароля нельзя создать курьера")
    def test_create_courier_without_password(self, courier_api, courier_helper):
        """Тест создания курьера без пароля"""
        courier_data = courier_helper.generate_courier_data()
        del courier_data["password"]  # Удаляем обязательное поле
        
        response = courier_api.create_courier(courier_data)
        
        # Проверь6: если одного из полей нет, запрос возвращает ошибку
        # Проверяем, что получили ошибку
        assert response.status_code == STATUS_BAD_REQUEST, \
            f"Ожидался статус {STATUS_BAD_REQUEST}, получен {response.status_code}"
        
        # Проверяем наличие сообщения об ошибке
        response_data = response.json()
        assert "message" in response_data, "В ответе отсутствует поле 'message'"
    
    @allure.title("Проверь7: Если создать курьера с существующим логином, вернётся ошибка")
    @allure.description("Проверяем обработку конфликта логинов")
    def test_create_courier_with_existing_login(self, courier_api, created_courier, courier_helper):
        """Тест создания курьера с уже существующим логином"""
        # Создаём нового курьера с тем же логином
        new_courier_data = courier_helper.generate_courier_data()
        new_courier_data["login"] = created_courier["login"]  # Используем существующий логин
        
        response = courier_api.create_courier(new_courier_data)
        
        # Проверь7: если создать пользователя с логином, который уже есть, возвращается ошибка
        # Проверяем, что получили ошибку конфликта
        assert response.status_code == STATUS_CONFLICT, \
            f"Ожидался статус {STATUS_CONFLICT}, получен {response.status_code}"
        
        # Проверяем текст ошибки
        response_data = response.json()
        assert "message" in response_data, "В ответе отсутствует поле 'message'"
        assert "этот логин уже используется" in response_data["message"].lower() or \
               "логин" in response_data["message"].lower(), \
            f"Неожиданное сообщение об ошибке: {response_data['message']}"
