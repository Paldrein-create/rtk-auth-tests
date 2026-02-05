# conftest.py
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import os


@pytest.fixture(scope="function")
def browser():
    """Фикстура для браузера"""
    # Настройки Chrome
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")

    # Путь к драйверу
    driver_path = os.path.join(os.path.dirname(__file__), "drivers", "chromedriver.exe")

    if not os.path.exists(driver_path):
        pytest.fail(f"ChromeDriver не найден: {driver_path}")

    # Создаем сервис
    service = Service(executable_path=driver_path)

    # Запускаем браузер
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(10)

    print(f"✅ Браузер запущен с драйвером: {driver_path}")

    yield driver

    # Закрываем браузер
    driver.quit()
    print("✅ Браузер закрыт")


@pytest.fixture(scope="session")
def base_url():
    """Базовый URL"""
    return "https://b2c.passport.rt.ru"


@pytest.fixture
def auth_page(browser, base_url):
    """Фикстура для страницы авторизации"""
    from pages.auth_page import AuthPage
    return AuthPage(browser, base_url)


@pytest.fixture
def test_data():
    """Фикстура для тестовых данных"""
    from data.config import TestData
    return TestData()