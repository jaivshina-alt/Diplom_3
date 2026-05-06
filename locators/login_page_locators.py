from selenium.webdriver.common.by import By


class LoginPageLocators:

    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    SUBMIT_BUTTON = (By.XPATH, "//button[text()='Войти']")
    LOGIN_HEADING = (By.XPATH, "//h2[text()='Вход']")
