import allure

from urls import Urls
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):

    @allure.step("Открыть страницу логина")
    def open_login_page(self):
        self.open(Urls.LOGIN_PAGE)

    @allure.step("Ввести email")
    def fill_email(self, email):
        self.fill_input(LoginPageLocators.EMAIL_INPUT, email)

    @allure.step("Ввести пароль")
    def fill_password(self, password):
        self.fill_input(LoginPageLocators.PASSWORD_INPUT, password)

    @allure.step("Кликнуть по кнопке 'Войти'")
    def click_submit(self):
        self.click(LoginPageLocators.SUBMIT_BUTTON)

    @allure.step("Авторизоваться с email и паролем")
    def login(self, email, password):
        self.fill_email(email)
        self.fill_password(password)
        self.click_submit()

    def is_login_heading_visible(self):
        return self.is_element_visible(LoginPageLocators.LOGIN_HEADING)
