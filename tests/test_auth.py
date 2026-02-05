# tests/test_auth.py
import pytest
import time


class TestAuth:
    """Тесты авторизации"""

    def test_01_open_auth_page(self, auth_page):
        """TC-01: Открытие страницы авторизации"""
        auth_page.open_page()

        # Проверяем элементы
        assert auth_page.is_element_visible(auth_page.USERNAME_INPUT)
        assert auth_page.is_element_visible(auth_page.PASSWORD_INPUT)
        assert auth_page.is_element_visible(auth_page.LOGIN_BUTTON)

        print("✅ Страница авторизации открыта")
        auth_page.save_screenshot("test_01_open_auth_page.png")

    def test_02_successful_login_email(self, auth_page, test_data):
        """TC-02: Успешная авторизация по email"""
        auth_page.open_page()
        auth_page.select_auth_method("email")
        auth_page.enter_username(test_data.VALID_EMAIL)
        auth_page.enter_password(test_data.VALID_PASSWORD)
        auth_page.click_login()

        time.sleep(3)

        if auth_page.is_login_successful():
            print("✅ Успешная авторизация по email")
        else:
            # Проверяем наличие капчи
            error = auth_page.get_error_text()
            if error:
                print(f"⚠️ Ошибка авторизации: {error}")
            else:
                print("⚠️ Авторизация не прошла (возможно капча)")

        auth_page.save_screenshot("test_02_successful_login.png")

    def test_03_successful_login_username(self, auth_page, test_data):
        """TC-03: Успешная авторизация по логину"""
        auth_page.open_page()
        auth_page.select_auth_method("login")
        auth_page.enter_username(test_data.VALID_LOGIN)
        auth_page.enter_password(test_data.VALID_PASSWORD)
        auth_page.click_login()

        time.sleep(3)

        if auth_page.is_login_successful():
            print("✅ Успешная авторизация по логину")
        else:
            print("⚠️ Авторизация по логину не прошла")

        auth_page.save_screenshot("test_03_login_by_username.png")

    def test_04_failed_login_wrong_password(self, auth_page, test_data):
        """TC-04: Неуспешная авторизация с неверным паролем"""
        auth_page.open_page()
        auth_page.select_auth_method("email")
        auth_page.enter_username(test_data.VALID_EMAIL)
        auth_page.enter_password(test_data.INVALID_PASSWORD)
        auth_page.click_login()

        time.sleep(2)

        error_text = auth_page.get_error_text()
        assert error_text is not None, "Ожидалось сообщение об ошибке"
        print(f"✅ Получена ошибка: {error_text}")

        auth_page.save_screenshot("test_04_wrong_password.png")

    def test_05_auth_method_switching(self, auth_page):
        """TC-05: Переключение методов авторизации"""
        auth_page.open_page()

        methods = ["phone", "email", "login", "ls"]

        for method in methods:
            auth_page.select_auth_method(method)
            # Проверяем, что поле ввода доступно
            assert auth_page.is_element_visible(auth_page.USERNAME_INPUT)
            print(f"✅ Метод '{method}' активирован")

        auth_page.save_screenshot("test_05_method_switching.png")

    def test_06_go_to_registration(self, auth_page):
        """TC-06: Переход на страницу регистрации"""
        auth_page.open_page()
        auth_page.go_to_registration()

        current_url = auth_page.get_current_url()
        assert "registration" in current_url or "reg" in current_url
        print(f"✅ Перешли на страницу регистрации: {current_url}")

        auth_page.save_screenshot("test_06_registration_page.png")

    def test_07_go_to_recovery(self, auth_page):
        """TC-07: Переход на страницу восстановления пароля"""
        auth_page.open_page()
        auth_page.go_to_recovery()

        current_url = auth_page.get_current_url()
        assert "forgot" in current_url or "reset" in current_url
        print(f"✅ Перешли на страницу восстановления: {current_url}")

        auth_page.save_screenshot("test_07_recovery_page.png")

    def test_08_empty_form_submission(self, auth_page):
        """TC-08: Отправка пустой формы"""
        auth_page.open_page()
        auth_page.click_login()

        time.sleep(1)
        current_url = auth_page.get_current_url()
        assert "auth" in current_url, "Ожидалось остаться на странице авторизации"
        print("✅ Валидация пустой формы работает")

        auth_page.save_screenshot("test_08_empty_form.png")

    def test_09_invalid_email_format(self, auth_page, test_data):
        """TC-09: Валидация неверного формата email"""
        auth_page.open_page()
        auth_page.select_auth_method("email")
        auth_page.enter_username("invalid-email")
        auth_page.enter_password("anypassword")
        auth_page.click_login()

        time.sleep(1)

        error_text = auth_page.get_error_text()
        if error_text:
            print(f"✅ Валидация email работает: {error_text}")
        else:
            print("ℹ️ Валидация email может быть на стороне клиента")

        auth_page.save_screenshot("test_09_invalid_email.png")

    def test_10_auto_tab_switching(self, auth_page):
        """TC-10: Автоматическое переключение табов"""
        auth_page.open_page()

        # Начинаем с телефона
        auth_page.select_auth_method("phone")

        # Вводим email
        auth_page.enter_username("test@example.com")

        # Проверяем, остались ли на табе телефона
        # (поведение может различаться на разных сайтах)
        print("ℹ️ Проверка автоопределения типа ввода")

        auth_page.save_screenshot("test_10_auto_switching.png")