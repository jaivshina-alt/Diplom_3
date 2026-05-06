import allure

from pages.home_page import HomePage
from pages.login_page import LoginPage
from data import TestUser


@allure.epic("Stellar Burgers UI")
@allure.feature("Авторизация")
class TestLogin:

    @allure.title("Тестовый пользователь успешно логинится через UI")
    def test_login_redirects_to_home(self, driver):
        home_page = HomePage(driver)
        login_page = LoginPage(driver)

        with allure.step("Открываем главную страницу"):
            home_page.open_home_page()

        with allure.step("Кликаем по 'Войти в аккаунт'"):
            home_page.click_login_account()

        with allure.step(f"Вводим email и пароль тестового пользователя ({TestUser.EMAIL})"):
            login_page.login(TestUser.EMAIL, TestUser.PASSWORD)

        with allure.step("Проверяем, что произошел переход на главную страницу"):
            assert home_page.is_constructor_heading_visible(), (
                "После логина не произошел переход на главную страницу"
            )
