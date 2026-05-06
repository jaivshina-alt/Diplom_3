import allure
import pytest
from selenium import webdriver

from pages.home_page import HomePage
from pages.login_page import LoginPage
from data import TestUser


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
   
    browser_name = request.param

    with allure.step(f"Запуск браузера: {browser_name}"):
        if browser_name == "chrome":
            options = webdriver.ChromeOptions()
            options.add_argument("--start-maximized")
            driver_instance = webdriver.Chrome(options=options)
        elif browser_name == "firefox":
            options = webdriver.FirefoxOptions()
            driver_instance = webdriver.Firefox(options=options)
            driver_instance.maximize_window()
        else:
            raise ValueError(f"Неподдерживаемый браузер: {browser_name}")

    yield driver_instance

    with allure.step(f"Закрытие браузера: {browser_name}"):
        driver_instance.quit()


@pytest.fixture
def logged_in_driver(driver):
    
    with allure.step(f"Логин тестового пользователя: {TestUser.EMAIL}"):
        home_page = HomePage(driver)
        home_page.open_home_page()
        home_page.close_modal_if_open()
        home_page.click_login_account()

        login_page = LoginPage(driver)
        login_page.login(TestUser.EMAIL, TestUser.PASSWORD)

        if not home_page.is_constructor_heading_visible():
            raise RuntimeError(
                "Не удалось залогиниться в фикстуре: "
                "после ввода логина и пароля не вернулись на главную страницу"
            )

    return driver
