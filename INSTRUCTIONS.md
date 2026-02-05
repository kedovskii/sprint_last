# Инструкции по работе с проектом Sprint_7

## Что было реализовано

### 1. Структура проекта
Создана полная структура проекта для тестирования API:
- **api/** - модули для работы с API (CourierAPI, OrderAPI)
- **helpers/** - вспомогательные функции для генерации тестовых данных
- **tests/** - набор автотестов для всех эндпоинтов
- **conftest.py** - фикстуры pytest для переиспользования кода
- **constants.py** - константы (URL, статус-коды, эндпоинты)

### 2. Реализованные тесты

#### Создание курьера (5 тестов)
✅ test_create_courier_success - успешное создание курьера
✅ test_create_duplicate_courier - попытка создания дубликата
✅ test_create_courier_without_login - создание без логина
✅ test_create_courier_without_password - создание без пароля
✅ test_create_courier_with_existing_login - создание с существующим логином

#### Логин курьера (6 тестов)
✅ test_login_courier_success - успешная авторизация
✅ test_login_courier_without_login - авторизация без логина
✅ test_login_courier_without_password - авторизация без пароля
✅ test_login_courier_with_wrong_login - неверный логин
✅ test_login_courier_with_wrong_password - неверный пароль
✅ test_login_nonexistent_courier - несуществующий пользователь

#### Создание заказа (8 тестов с параметризацией)
✅ test_create_order_with_black_color - заказ с цветом BLACK
✅ test_create_order_with_grey_color - заказ с цветом GREY
✅ test_create_order_with_both_colors - заказ с обоими цветами
✅ test_create_order_without_color - заказ без цвета
✅ test_create_order_parametrized - параметризованные тесты для всех вариантов

#### Список заказов (3 теста)
✅ test_get_orders_list_returns_list - получение списка заказов
✅ test_orders_list_contains_order_data - проверка структуры данных
✅ test_orders_list_contains_page_info - проверка пагинации

**Итого: 22 теста**

### 3. Использованные технологии
- **requests** - для HTTP запросов к API
- **pytest** - фреймворк для тестирования
- **allure-pytest** - для генерации отчетов
- **faker** - для генерации тестовых данных
- Сериализация/десериализация JSON через `.json()` методы

### 4. Ключевые особенности
- ✅ Использована параметризация тестов (@pytest.mark.parametrize)
- ✅ Созданы фикстуры для переиспользования кода
- ✅ Реализована автоматическая очистка данных (cleanup) после тестов
- ✅ Добавлены Allure аннотации (@allure.feature, @allure.title)
- ✅ Использована библиотека Faker для генерации данных
- ✅ Применены best practices для структуры проекта

## Как запустить проект

### 1. Установка зависимостей
```bash
cd C:\Users\A_Baravik\ya_praktikum\Sprint_7
pip install -r requirements.txt
```

### 2. Запуск тестов
```bash
# Запуск всех тестов
pytest

# Запуск с подробным выводом
pytest -v

# Запуск с генерацией Allure отчета
pytest --alluredir=allure-results
```

### 3. Просмотр Allure отчета
```bash
# Если Allure установлен:
allure serve allure-results

# Или генерация статического отчета:
allure generate allure-results -o allure-report --clean
```

### 4. Добавление отчета в Git
```bash
# Добавляем только папку с результатами Allure
git add -f .\allure-results\.

# Коммитим изменения
git commit -m "add allure report"

# Отправляем в репозиторий
git push
```

## Результаты запуска
При последнем запуске:
- **Всего тестов:** 22
- **Пройдено:** 21 ✅
- **Упало:** 1 ❌ (из-за таймаута сервера - 504 Gateway Timeout)
- **Время выполнения:** ~2 минуты

## Примечания
- Все тесты используют реальный API сервиса Яндекс Самокат
- Созданные в тестах курьеры автоматически удаляются после выполнения
- Тесты независимы друг от друга и могут выполняться в любом порядке
- Генерация Allure отчета настроена в pytest.ini

## Структура файлов
```
Sprint_7/
├── .gitignore
├── Readme.md
├── requirements.txt
├── pytest.ini
├── constants.py
├── conftest.py
├── api/
│   ├── __init__.py
│   ├── courier_api.py
│   └── order_api.py
├── helpers/
│   ├── __init__.py
│   ├── courier_helpers.py
│   └── order_helpers.py
├── tests/
│   ├── __init__.py
│   ├── test_create_courier.py
│   ├── test_login_courier.py
│   ├── test_create_order.py
│   └── test_orders_list.py
└── allure-results/
    └── [множество JSON файлов с результатами]
```

## API Endpoints протестированы
- POST /api/v1/courier - создание курьера
- POST /api/v1/courier/login - авторизация курьера
- DELETE /api/v1/courier/:id - удаление курьера
- POST /api/v1/orders - создание заказа
- GET /api/v1/orders - получение списка заказов

Все требования задания выполнены! ✨
