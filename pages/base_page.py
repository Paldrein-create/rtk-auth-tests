# pages/base_page.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    def __init__(self, browser, url):
        self.browser = browser
        self.url = url
        self.wait = WebDriverWait(browser, 10)

    def open(self):
        """Открыть страницу"""
        self.browser.get(self.url)
        print(f"🌐 Открыта страница: {self.url}")

    def find_element(self, locator, timeout=10):
        """Найти элемент"""
        return WebDriverWait(self.browser, timeout).until(
            EC.presence_of_element_located(locator),
            message=f"Элемент {locator} не найден"
        )

    def find_elements(self, locator, timeout=10):
        """Найти элементы"""
        return WebDriverWait(self.browser, timeout).until(
            EC.presence_of_all_elements_located(locator),
            message=f"Элементы {locator} не найдены"
        )

    def click_element(self, locator):
        """Кликнуть по элементу"""
        element = self.find_element(locator)
        element.click()

    def input_text(self, locator, text):
        """Ввести текст"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Получить текст элемента"""
        return self.find_element(locator).text

    def is_element_visible(self, locator, timeout=5):
        """Проверить видимость элемента"""
        try:
            WebDriverWait(self.browser, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def get_current_url(self):
        """Получить текущий URL"""
        return self.browser.current_url

    def save_screenshot(self, filename):
        """Сохранить скриншот"""
        self.browser.save_screenshot(filename)
        print(f"📸 Скриншот сохранен: {filename}")