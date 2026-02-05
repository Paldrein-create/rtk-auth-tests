from .base_page import BasePage
from selenium.webdriver.common.by import By


class RegPage(BasePage):
    # Локаторы
    FIRST_NAME_INPUT = (By.NAME, "firstName")
    LAST_NAME_INPUT = (By.NAME, "lastName")
    REGION_INPUT = (By.XPATH, "//input[@autocomplete='new-password']")
    EMAIL_PHONE_INPUT = (By.ID, "address")
    PASSWORD_INPUT = (By.ID, "password")
    CONFIRM_PASSWORD_INPUT = (By.ID, "password-confirm")
    REGISTER_BUTTON = (By.NAME, "register")

    ERROR_MESSAGE = (By.CLASS_NAME, "rt-input-container__meta--error")

    def __init__(self, browser, url):
        super().__init__(browser, url)

    def enter_first_name(self, first_name):
        self.input_text(self.FIRST_NAME_INPUT, first_name)

    def enter_last_name(self, last_name):
        self.input_text(self.LAST_NAME_INPUT, last_name)

    def enter_email_phone(self, email_phone):
        self.input_text(self.EMAIL_PHONE_INPUT, email_phone)

    def enter_password(self, password):
        self.input_text(self.PASSWORD_INPUT, password)

    def enter_confirm_password(self, password):
        self.input_text(self.CONFIRM_PASSWORD_INPUT, password)

    def submit(self):
        self.click_element(self.REGISTER_BUTTON)

    def get_first_name_error(self):
        """Получить ошибку для поля имени"""
        return self._get_field_error(self.FIRST_NAME_INPUT)

    def _get_field_error(self, field_locator):
        """Вспомогательный метод для получения ошибки поля"""
        field = self.find_element(field_locator)
        error_element = field.find_element(By.XPATH, "./following-sibling::span[contains(@class, 'meta--error')]")
        return error_element.text if error_element else ""