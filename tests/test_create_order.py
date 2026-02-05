import allure
import pytest
from api.order_api import OrderAPI
from helpers.order_helpers import OrderHelper
from constants import STATUS_CREATED


@allure.feature("Создание заказа")
class TestCreateOrder:
    """Тесты для проверки создания заказа"""
    
    @pytest.fixture
    def order_api(self):
        """Фикстура для API заказов"""
        return OrderAPI()
    
    @pytest.fixture
    def order_helper(self):
        """Фикстура для вспомогательных функций заказов"""
        return OrderHelper()
    
    @allure.title("Проверь1: можно создать заказ с цветом BLACK")
    @allure.description("Проверяем создание заказа с одним цветом BLACK")
    @pytest.mark.parametrize("color", [["BLACK"]])
    def test_create_order_with_black_color(self, order_api, order_helper, color):
        """Тест создания заказа с цветом BLACK"""
        # Проверь1: можно указать один из цветов — BLACK или GREY
        order_data = order_helper.generate_order_data(color=color)
        response = order_api.create_order(order_data)
        
        # Проверяем статус код
        assert response.status_code == STATUS_CREATED, \
            f"Ожидался статус {STATUS_CREATED}, получен {response.status_code}"
        
        # Проверь4: тело ответа содержит track
        response_data = response.json()
        assert "track" in response_data, "В ответе отсутствует поле 'track'"
        assert isinstance(response_data["track"], int), "Поле 'track' должно быть числом"
    
    @allure.title("Проверь1: можно создать заказ с цветом GREY")
    @allure.description("Проверяем создание заказа с одним цветом GREY")
    @pytest.mark.parametrize("color", [["GREY"]])
    def test_create_order_with_grey_color(self, order_api, order_helper, color):
        """Тест создания заказа с цветом GREY"""        # Проверь1: можно указать один из цветов — BLACK или GREY        order_data = order_helper.generate_order_data(color=color)
        response = order_api.create_order(order_data)
        
        # Проверяем статус код
        assert response.status_code == STATUS_CREATED, \
            f"Ожидался статус {STATUS_CREATED}, получен {response.status_code}"
        
        # Проверь4: тело ответа содержит track
        response_data = response.json()
        assert "track" in response_data, "В ответе отсутствует поле 'track'"
        assert isinstance(response_data["track"], int), "Поле 'track' должно быть числом"
    
    @allure.title("Проверь2: можно создать заказ с обоими цветами")
    @allure.description("Проверяем создание заказа с двумя цветами BLACK и GREY")
    @pytest.mark.parametrize("color", [["BLACK", "GREY"]])
    def test_create_order_with_both_colors(self, order_api, order_helper, color):
        """Тест создания заказа с обоими цветами"""        # Проверь2: можно указать оба цвета        order_data = order_helper.generate_order_data(color=color)
        response = order_api.create_order(order_data)
        
        # Проверяем статус код
        assert response.status_code == STATUS_CREATED, \
            f"Ожидался статус {STATUS_CREATED}, получен {response.status_code}"
        
        # Проверь4: тело ответа содержит track
        # Проверяем, что в ответе есть track
        response_data = response.json()
        assert "track" in response_data, "В ответе отсутствует поле 'track'"
        assert isinstance(response_data["track"], int), "Поле 'track' должно быть числом"
    
    @allure.title("Проверь3: можно создать заказ без указания цвета")
    @allure.description("Проверяем создание заказа без указания цвета самоката")
    def test_create_order_without_color(self, order_api, order_helper):
        """Тест создания заказа без цвета"""
        # Проверь3: можно совсем не указывать цвет
        order_data = order_helper.generate_order_data(color=None)
        response = order_api.create_order(order_data)
        
        # Проверяем статус код
        assert response.status_code == STATUS_CREATED, \
            f"Ожидался статус {STATUS_CREATED}, получен {response.status_code}"
        
        # Проверь4: тело ответа содержит track
        # Проверяем, что в ответе есть track
        response_data = response.json()
        assert "track" in response_data, "В ответе отсутствует поле 'track'"
        assert isinstance(response_data["track"], int), "Поле 'track' должно быть числом"
    
    @allure.title("Параметризованный тест создания заказа с разными цветами")
    @allure.description("Проверяем все варианты указания цвета через параметризацию")
    @pytest.mark.parametrize("color,description", [
        (["BLACK"], "только BLACK"),
        (["GREY"], "только GREY"),
        (["BLACK", "GREY"], "оба цвета"),
        ([], "пустой список цветов")
    ])
    def test_create_order_parametrized(self, order_api, order_helper, color, description):
        """Параметризованный тест создания заказа"""
        order_data = order_helper.generate_order_data(color=color if color else None)
        response = order_api.create_order(order_data)
        
        # Проверяем статус код
        assert response.status_code == STATUS_CREATED, \
            f"Ожидался статус {STATUS_CREATED} для {description}, получен {response.status_code}"
        
        # Проверяем, что в ответе есть track
        response_data = response.json()
        assert "track" in response_data, f"В ответе отсутствует поле 'track' для {description}"
        assert isinstance(response_data["track"], int), \
            f"Поле 'track' должно быть числом для {description}"
        assert response_data["track"] > 0, \
            f"Track должен быть положительным числом для {description}"
