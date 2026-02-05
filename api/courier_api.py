import requests
from constants import (
    BASE_URL, 
    COURIER_CREATE_ENDPOINT, 
    COURIER_LOGIN_ENDPOINT,
    COURIER_DELETE_ENDPOINT
)


class CourierAPI:
    """Класс для работы с API курьеров"""
    
    def __init__(self):
        self.base_url = BASE_URL
    
    def create_courier(self, courier_data):
        """
        Создание курьера
        :param courier_data: словарь с данными курьера (login, password, firstName)
        :return: response объект
        """
        url = f"{self.base_url}{COURIER_CREATE_ENDPOINT}"
        response = requests.post(url, json=courier_data)
        return response
    
    def login_courier(self, credentials):
        """
        Авторизация курьера
        :param credentials: словарь с логином и паролем (login, password)
        :return: response объект
        """
        url = f"{self.base_url}{COURIER_LOGIN_ENDPOINT}"
        response = requests.post(url, json=credentials)
        return response
    
    def delete_courier(self, courier_id):
        """
        Удаление курьера
        :param courier_id: ID курьера
        :return: response объект
        """
        url = f"{self.base_url}{COURIER_DELETE_ENDPOINT}/{courier_id}"
        response = requests.delete(url)
        return response
