import allure
import pytest
from api.order_api import OrderAPI
from constants import STATUS_OK


@allure.feature("Список заказов")
class TestOrdersList:
    """Тесты для проверки получения списка заказов"""
    
    @pytest.fixture
    def order_api(self):
        """Фикстура для API заказов"""
        return OrderAPI()
    
    @allure.title("В теле ответа возвращается список заказов")
    @allure.description("Проверяем, что API возвращает список заказов")
    def test_get_orders_list_returns_list(self, order_api):
        """Тест получения списка заказов"""
        response = order_api.get_orders_list()
        
        # Проверяем статус код
        assert response.status_code == STATUS_OK, \
            f"Ожидался статус {STATUS_OK}, получен {response.status_code}"
        
        # Проверяем, что в ответе есть orders
        response_data = response.json()
        assert "orders" in response_data, "В ответе отсутствует поле 'orders'"
        
        # Проверяем, что orders - это список
        assert isinstance(response_data["orders"], list), \
            "Поле 'orders' должно быть списком"
    
    @allure.title("Список заказов содержит информацию о заказах")
    @allure.description("Проверяем структуру данных в списке заказов")
    def test_orders_list_contains_order_data(self, order_api):
        """Тест проверки структуры данных заказа"""
        response = order_api.get_orders_list()
        
        # Проверяем статус код
        assert response.status_code == STATUS_OK, \
            f"Ожидался статус {STATUS_OK}, получен {response.status_code}"
        
        response_data = response.json()
        orders = response_data.get("orders", [])
        
        # Если есть заказы, проверяем структуру первого заказа
        if len(orders) > 0:
            first_order = orders[0]
            
            # Проверяем наличие основных полей в заказе
            expected_fields = ["id", "firstName", "lastName", "address", "metroStation", "phone"]
            for field in expected_fields:
                assert field in first_order, \
                    f"В заказе отсутствует поле '{field}'"
    
    @allure.title("Проверка наличия pageInfo в ответе")
    @allure.description("Проверяем, что в ответе есть информация о пагинации")
    def test_orders_list_contains_page_info(self, order_api):
        """Тест проверки наличия информации о пагинации"""
        response = order_api.get_orders_list()
        
        # Проверяем статус код
        assert response.status_code == STATUS_OK, \
            f"Ожидался статус {STATUS_OK}, получен {response.status_code}"
        
        response_data = response.json()
        
        # Проверяем наличие pageInfo
        assert "pageInfo" in response_data, "В ответе отсутствует поле 'pageInfo'"
        
        page_info = response_data["pageInfo"]
        
        # Проверяем структуру pageInfo
        assert "page" in page_info, "В pageInfo отсутствует поле 'page'"
        assert "total" in page_info, "В pageInfo отсутствует поле 'total'"
        assert "limit" in page_info, "В pageInfo отсутствует поле 'limit'"
