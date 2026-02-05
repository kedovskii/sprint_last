import random
import string
from faker import Faker


class CourierHelper:
    """Вспомогательный класс для работы с данными курьеров"""
    
    def __init__(self):
        self.faker = Faker('ru_RU')
    
    @staticmethod
    def generate_random_string(length):
        """
        Генерация случайной строки из букв нижнего регистра
        :param length: длина строки
        :return: случайная строка
        """
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for _ in range(length))
    
    def generate_courier_data(self):
        """
        Генерация данных для нового курьера
        :return: словарь с данными курьера
        """
        return {
            "login": self.generate_random_string(10),
            "password": self.generate_random_string(10),
            "firstName": self.faker.first_name()
        }
