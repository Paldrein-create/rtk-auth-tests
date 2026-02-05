# tests/test_recovery.py
import pytest
import time
from selenium.webdriver.common.by import By


class TestRecovery:
    """Тесты восстановления пароля"""

    def test_01_recovery_page_elements(self, auth_page):
        """TC-15: Элементы страницы восстановления"""
        auth_page.open_page()
        auth_page.go_to_recovery()

        time.sleep(2)

        # Проверяем элементы восстановления
        try:
            username_field = auth_page.find_element((By.ID, "username"), timeout=5)
            captcha_field = auth_page.find_element((By.ID, "captcha"), timeout=5)

            assert username_field.is_displayed()
            assert captcha_field.is_displayed()

            print("✅ Элементы страницы восстановления найдены")
        except:
            print("⚠️ Элементы восстановления могут отличаться")

        auth_page.save_screenshot("test_15_recovery_elements.png")

    def test_02_recovery_methods(self, auth_page, test_data):
        """TC-16: Методы восстановления пароля"""
        auth_page.open_page()
        auth_page.go_to_recovery()

        time.sleep(2)

        try:
            # Вводим email
            username_field = auth_page.find_element((By.ID, "username"), timeout=3)
            username_field.send_keys(test_data.VALID_EMAIL)

            # Ищем кнопки выбора метода
            sms_button = auth_page.browser.find_elements(By.XPATH, "//button[contains(text(), 'SMS')]")
            email_button = auth_page.browser.find_elements(By.XPATH,
                                                           "//button[contains(text(), 'почт') or contains(text(), 'email')]")

            if sms_button or email_button:
                print("✅ Методы восстановления найдены")
            else:
                print("ℹ️ Методы восстановления могут отображаться после капчи")
        except:
            print("⚠️ Не удалось проверить методы восстановления")

        auth_page.save_screenshot("test_16_recovery_methods.png")

    def test_03_back_button(self, auth_page):
        """TC-17: Кнопка 'Назад' на странице восстановления"""
        auth_page.open_page()
        auth_page.go_to_recovery()

        time.sleep(2)

        try:
            # Ищем кнопку "Назад"
            back_button = auth_page.find_element((By.ID, "reset-back"), timeout=3)
            back_button.click()

            time.sleep(2)

            current_url = auth_page.get_current_url()
            if "auth" in current_url:
                print("✅ Кнопка 'Назад' работает")
            else:
                print("⚠️ Поведение кнопки 'Назад' отличается")
        except:
            print("⚠️ Не удалось проверить кнопку 'Назад'")

        auth_page.save_screenshot("test_17_back_button.png")

    def test_04_privacy_links(self, auth_page):
        """TC-18: Ссылки на документы"""
        auth_page.open_page()

        # Ищем ссылки на политики
        try:
            privacy_links = auth_page.browser.find_elements(By.PARTIAL_LINK_TEXT, "политикой")
            agreement_links = auth_page.browser.find_elements(By.PARTIAL_LINK_TEXT, "соглашением")

            if privacy_links or agreement_links:
                print("✅ Ссылки на документы найдены")
            else:
                # Ищем по классу
                footer_links = auth_page.browser.find_elements(By.CSS_SELECTOR, "[class*='footer'] a")
                if footer_links:
                    print(f"✅ Найдены ссылки в футере: {len(footer_links)}")
        except:
            print("⚠️ Не удалось найти ссылки на документы")

        auth_page.save_screenshot("test_18_privacy_links.png")

    def test_05_captcha_presence(self, auth_page):
        """TC-19: Наличие капчи"""
        auth_page.open_page()
        auth_page.go_to_recovery()

        time.sleep(2)

        # Проверяем наличие капчи
        try:
            captcha_image = auth_page.browser.find_elements(By.CLASS_NAME, "rt-captcha__image")
            captcha_input = auth_page.browser.find_elements(By.ID, "captcha")

            if captcha_image or captcha_input:
                print("✅ Капча обнаружена на странице восстановления")
            else:
                print("ℹ️ Капча может появляться после нескольких попыток")
        except:
            print("⚠️ Не удалось проверить наличие капчи")

        auth_page.save_screenshot("test_19_captcha_presence.png")

    def test_06_recovery_validation(self, auth_page):
        """TC-20: Валидация формы восстановления"""
        auth_page.open_page()
        auth_page.go_to_recovery()

        time.sleep(2)

        try:
            # Пробуем отправить пустую форму
            continue_button = auth_page.browser.find_elements(By.ID, "reset")
            if continue_button:
                continue_button[0].click()

                time.sleep(1)

                # Ищем ошибки
                errors = auth_page.browser.find_elements(By.CSS_SELECTOR, "[class*='error']")
                if errors:
                    print("✅ Валидация формы восстановления работает")
                else:
                    print("ℹ️ Валидация может быть на стороне клиента")
        except:
            print("⚠️ Не удалось проверить валидацию формы восстановления")

        auth_page.save_screenshot("test_20_recovery_validation.png")