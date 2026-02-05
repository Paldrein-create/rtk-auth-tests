# pages/auth_page.py
from .base_page import BasePage
from selenium.webdriver.common.by import By
import time


class AuthPage(BasePage):
    """Страница авторизации"""

    # Локаторы
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "kc-login")

    # Табы
    PHONE_TAB = (By.ID, "t-btn-tab-phone")
    EMAIL_TAB = (By.ID, "t-btn-tab-mail")
    LOGIN_TAB = (By.ID, "t-btn-tab-login")
    LS_TAB = (By.ID, "t-btn-tab-ls")

    # Ссылки
    REGISTER_LINK = (By.ID, "kc-register")
    FORGOT_PASSWORD_LINK = (By.ID, "forgot_password")

    # Сообщения
    ERROR_MESSAGE = (By.ID, "form-error-message")

    def __init__(self, browser, base_url):
        url = f"{base_url}/auth"
        super().__init__(browser, url)

    def open_page(self):
        """Открыть страницу авторизации"""
        self.open()
        time.sleep(2)
        return self

    def select_auth_method(self, method):
        """Выбрать метод авторизации"""
        methods = {
            "phone": self.PHONE_TAB,
            "email": self.EMAIL_TAB,
            "login": self.LOGIN_TAB,
            "ls": self.LS_TAB
        }

        if method in methods:
            self.click_element(methods[method])
            print(f"✅ Выбран метод: {method}")
        return self

    def enter_username(self, username):
        """Ввести логин/email/телефон"""
        self.input_text(self.USERNAME_INPUT, username)
        print(f"✅ Введен username: {username}")
        return self

    def enter_password(self, password):
        """Ввести пароль"""
        self.input_text(self.PASSWORD_INPUT, password)
        print("✅ Введен пароль")
        return self

    def click_login(self):
        """Нажать кнопку Войти"""
        self.click_element(self.LOGIN_BUTTON)
        print("✅ Нажата кнопка 'Войти'")
        time.sleep(2)
        return self

    def go_to_registration(self):
        """Перейти к регистрации"""
        self.click_element(self.REGISTER_LINK)
        print("✅ Переход к регистрации")
        time.sleep(2)
        return self

    def go_to_recovery(self):
        """Перейти к восстановлению пароля"""
        self.click_element(self.FORGOT_PASSWORD_LINK)
        print("✅ Переход к восстановлению пароля")
        time.sleep(2)
        return self

    def get_error_text(self):
        """Получить текст ошибки"""
        try:
            error = self.find_element(self.ERROR_MESSAGE, timeout=3)
            return error.text
        except:
            return None

    def is_login_successful(self):
        """Проверить успешность авторизации"""
        current_url = self.get_current_url()
        success_indicators = ["account_b2c", "lk.rt.ru", "profile.rt.ru"]

        for indicator in success_indicators:
            if indicator in current_url:
                return True
        return False