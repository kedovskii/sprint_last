import pytest
import requests
from helpers.courier_helpers import CourierHelper
from api.courier_api import CourierAPI


@pytest.fixture
def courier_api():
    """Фикстура для работы с API курьеров"""
    return CourierAPI()


@pytest.fixture
def courier_helper():
    """Фикстура для вспомогательных функций работы с курьерами"""
    return CourierHelper()


@pytest.fixture
def created_courier(courier_api, courier_helper):
    """Фикстура создает курьера и возвращает его данные, удаляет после теста"""
    courier_data = courier_helper.generate_courier_data()
    response = courier_api.create_courier(courier_data)
    
    yield courier_data
    
    # Cleanup: удаляем курьера после теста
    if response.status_code == 201:
        login_response = courier_api.login_courier({
            "login": courier_data["login"],
            "password": courier_data["password"]
        })
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            if courier_id:
                courier_api.delete_courier(courier_id)
