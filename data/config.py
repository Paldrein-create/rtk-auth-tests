# data/config.py
class TestData:
    """Актуальные тестовые данные для Ростелеком"""

    # Данные для успешной авторизации
    VALID_EMAIL = "Paldrein@yandex.ru"
    VALID_PASSWORD = "Qwert1y1!"
    VALID_LOGIN = "rtkid_1770281515447"

    # Персональные данные
    FIRST_NAME = "Артём"
    LAST_NAME = "Вендеревских"
    REGION = "Новосибирская обл"

    # Невалидные данные для негативных тестов
    INVALID_EMAIL = "wrong@example.com"
    INVALID_PASSWORD = "WrongPass123!"

    # Тестовые данные для регистрации
    TEST_EMAIL = "test_autogen@yandex.ru"
    TEST_PHONE = "79123456789"

    # Правила пароля
    PASSWORD_RULES = {
        'min_length': 8,
        'require_uppercase': True,
        'require_lowercase': True,
        'require_digit': True,
        'require_special': True,
        'no_cyrillic': True
    }