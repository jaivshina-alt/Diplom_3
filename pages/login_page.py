import allure
from selenium.webdriver.common.by import By

from urls import Urls
from pages.base_page import BasePage


class LoginPage(BasePage):
    
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    SUBMIT_BUTTON = (By.XPATH, "//button[text()='Войти']")
    LOGIN_HEADING = (By.XPATH, "//h2[text()='Вход']")

    @allure.step("Открыть страницу логина")
    def open_login_page(self):
        self.open(Urls.LOGIN_PAGE)

    @allure.step("Ввести email")
    def fill_email(self, email):
        self.fill_input(self.EMAIL_INPUT, email)

    @allure.step("Ввести пароль")
    def fill_password(self, password):
        self.fill_input(self.PASSWORD_INPUT, password)

    @allure.step("Кликнуть по кнопке 'Войти'")
    def click_submit(self):
        self.click(self.SUBMIT_BUTTON)

    @allure.step("Авторизоваться с email и паролем")
    def login(self, email, password):
        self.fill_email(email)
        self.fill_password(password)
        self.click_submit()

    def is_login_heading_visible(self):
        return self.is_element_visible(self.LOGIN_HEADING)