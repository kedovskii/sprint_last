from faker import Faker


class OrderHelper:
    """Вспомогательный класс для работы с данными заказов"""
    
    def __init__(self):
        self.faker = Faker('ru_RU')
    
    def generate_order_data(self, color=None):
        """
        Генерация данных для нового заказа
        :param color: цвет самоката (список): ["BLACK"], ["GREY"], ["BLACK", "GREY"] или None
        :return: словарь с данными заказа
        """
        order_data = {
            "firstName": self.faker.first_name(),
            "lastName": self.faker.last_name(),
            "address": self.faker.address(),
            "metroStation": 4,
            "phone": self.faker.phone_number(),
            "rentTime": self.faker.random_int(min=1, max=7),
            "deliveryDate": "2026-02-10",
            "comment": self.faker.sentence()
        }
        
        if color is not None:
            order_data["color"] = color
        
        return order_data
