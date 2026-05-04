import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from urls import Urls
from pages.base_page import BasePage


class HomePage(BasePage):

    # Шапка сайта 
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")
    CONSTRUCTOR_TAB = (By.XPATH, "//p[text()='Конструктор']")
    FEED_TAB = (By.XPATH, "//p[text()='Лента Заказов']")
    
    #Страница 'Лента заказов'
    FEED_HEADING = (By.XPATH, "//h1[text()='Лента заказов']")

    # Ингредиенты
    ANY_INGREDIENT = (By.CSS_SELECTOR, '[class*="BurgerIngredient_ingredient"]')
    INGREDIENT_BY_NAME = "//p[text()='{name}']/ancestor::a"

    # Конструктор
    CONSTRUCTOR_DROP_ZONE = (By.CSS_SELECTOR, '[class*="BurgerConstructor_basket"]')
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    CONSTRUCTOR_HEADING = (By.XPATH, "//h1[text()='Соберите бургер']")

    # Окно с деталями ингредиента
    INGREDIENT_MODAL = (By.CSS_SELECTOR, '[class*="Modal_modal__"]')
    INGREDIENT_MODAL_HEADING = (By.XPATH, "//h2[text()='Детали ингредиента']")
    INGREDIENT_MODAL_CLOSE_BUTTON = (
        By.CSS_SELECTOR,
        '[class*="Modal_modal__"] button[type="button"]',
    )

    # Номер заказа в окне после оформления заказа
    ORDER_MODAL_NUMBER = (By.CSS_SELECTOR, 'h2[class*="Modal_modal__title"]')

    # Счетчик ингредиента
    INGREDIENT_COUNTER_TEMPLATE = (
        "//p[text()='{name}']/ancestor::a"
        "//p[contains(@class, 'counter_counter__num')]"
    )
    

    # Навигация 
    @allure.step("Открыть главную страницу")
    def open_home_page(self):
        self.open(Urls.HOME_PAGE)

    @allure.step("Кликнуть по кнопке 'Личный Кабинет'")
    def click_personal_account(self):
        self.click(self.PERSONAL_ACCOUNT_BUTTON)

    @allure.step("Кликнуть по 'Войти в аккаунт'")
    def click_login_account(self):
        self.click(self.LOGIN_ACCOUNT_BUTTON)

    @allure.step("Кликнуть по вкладке 'Конструктор'")
    def click_constructor_tab(self):
        self.click(self.CONSTRUCTOR_TAB)

    @allure.step("Кликнуть по вкладке 'Лента Заказов'")
    def click_feed_tab(self):
        self.click(self.FEED_TAB)

    def is_constructor_heading_visible(self):
        return self.is_element_visible(self.CONSTRUCTOR_HEADING)

    def is_feed_heading_visible(self):
        return self.is_element_visible(self.FEED_HEADING)

    # Ингредиенты и детальное окно 
    @allure.step("Кликнуть по первому ингредиенту в списке")
    def click_first_ingredient(self):
        self.click(self.ANY_INGREDIENT)

    def is_ingredient_modal_visible(self):
        return self.is_element_visible(self.INGREDIENT_MODAL_HEADING)

    def is_ingredient_modal_invisible(self):
        try:
            self.wait_for_element_invisible(self.INGREDIENT_MODAL)
            return True
        except Exception:
            return False

    @allure.step("Закрыть окно с деталями ингредиента кликом по крестику")
    def close_ingredient_modal(self):
        self.click(self.INGREDIENT_MODAL_CLOSE_BUTTON)

    @allure.step("Перетащить ингредиент '{name}' в конструктор")
    def drag_ingredient_to_constructor(self, name):
        ingredient_locator = (By.XPATH, self.INGREDIENT_BY_NAME.format(name=name))
        self.drag_and_drop(ingredient_locator, self.CONSTRUCTOR_DROP_ZONE)

    def get_ingredient_counter(self, name):
        """Возвращает значение счетчика ингредиента (или 0, если счётчика нет)."""
        locator = (By.XPATH, self.INGREDIENT_COUNTER_TEMPLATE.format(name=name))
        try:
            text = self.wait_for_element_visible(locator, timeout=3).text
            return int(text)
        except Exception:
            return 0

    # Оформление заказа 
    @allure.step("Кликнуть по кнопке 'Оформить заказ'")
    def click_place_order(self):
        self.click(self.PLACE_ORDER_BUTTON)

    @allure.step("Дождаться появления номера заказа в окне")
    def wait_for_order_number(self, timeout=60):
        
        def order_number_is_real(_driver):
            try:
                element = _driver.find_element(*self.ORDER_MODAL_NUMBER)
                text = element.text.strip()
                if text and text.isdigit() and len(text) >= 5:
                    return text
                return False
            except Exception:
                return False

        return WebDriverWait(self.driver, timeout).until(order_number_is_real)

    @allure.step("Создать заказ: добавить булку и оформить")
    def create_order(self, ingredient_name="Краторная булка N-200i"):
        
        self.drag_ingredient_to_constructor(ingredient_name)
        self.click_place_order()
        return self.wait_for_order_number()
