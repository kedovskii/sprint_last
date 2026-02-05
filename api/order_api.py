import requests
from constants import BASE_URL, ORDERS_CREATE_ENDPOINT, ORDERS_LIST_ENDPOINT


class OrderAPI:
    """Класс для работы с API заказов"""
    
    def __init__(self):
        self.base_url = BASE_URL
    
    def create_order(self, order_data):
        """
        Создание заказа
        :param order_data: словарь с данными заказа
        :return: response объект
        """
        url = f"{self.base_url}{ORDERS_CREATE_ENDPOINT}"
        response = requests.post(url, json=order_data)
        return response
    
    def get_orders_list(self):
        """
        Получение списка заказов
        :return: response объект
        """
        url = f"{self.base_url}{ORDERS_LIST_ENDPOINT}"
        response = requests.get(url)
        return response
