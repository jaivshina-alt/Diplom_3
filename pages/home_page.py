import allure
from selenium.webdriver.common.by import By

from urls import Urls
from pages.base_page import BasePage
from locators.home_page_locators import HomePageLocators


class HomePage(BasePage):

    # Навигация 
    @allure.step("Открыть главную страницу")
    def open_home_page(self):
        self.open(Urls.HOME_PAGE)

    @allure.step("Кликнуть по кнопке 'Личный Кабинет'")
    def click_personal_account(self):
        self.click(HomePageLocators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step("Кликнуть по 'Войти в аккаунт'")
    def click_login_account(self):
        self.click(HomePageLocators.LOGIN_ACCOUNT_BUTTON)

    @allure.step("Кликнуть по вкладке 'Конструктор'")
    def click_constructor_tab(self):
        self.click(HomePageLocators.CONSTRUCTOR_TAB)

    @allure.step("Кликнуть по вкладке 'Лента Заказов'")
    def click_feed_tab(self):
        self.click(HomePageLocators.FEED_TAB)

    def is_constructor_heading_visible(self):
        return self.is_element_visible(HomePageLocators.CONSTRUCTOR_HEADING)

    def is_feed_heading_visible(self):
        return self.is_element_visible(HomePageLocators.FEED_HEADING)

    # Ингредиенты и детальное окно
    @allure.step("Кликнуть по первому ингредиенту в списке")
    def click_first_ingredient(self):
        self.click(HomePageLocators.ANY_INGREDIENT)

    def is_ingredient_modal_visible(self):
        return self.is_element_visible(HomePageLocators.INGREDIENT_MODAL_HEADING)

    def is_ingredient_modal_invisible(self):
        try:
            self.wait_for_element_invisible(HomePageLocators.INGREDIENT_MODAL)
            return True
        except Exception:
            return False

    @allure.step("Закрыть окно с деталями ингредиента кликом по крестику")
    def close_ingredient_modal(self):
        self.click(HomePageLocators.INGREDIENT_MODAL_CLOSE_BUTTON)

    @allure.step("Закрыть открытую модалку, если она есть")
    def close_modal_if_open(self):
       
        try:
            self.wait_for_element_visible(
                HomePageLocators.INGREDIENT_MODAL_CLOSE_BUTTON, timeout=2
            )
            self.click(HomePageLocators.INGREDIENT_MODAL_CLOSE_BUTTON)
            self.wait_for_element_invisible(
                HomePageLocators.INGREDIENT_MODAL, timeout=5
            )
        except Exception:
           
            pass

    @allure.step("Перетащить ингредиент '{name}' в конструктор")
    def drag_ingredient_to_constructor(self, name):
        ingredient_locator = (
            By.XPATH,
            HomePageLocators.INGREDIENT_BY_NAME_TEMPLATE.format(name=name),
        )
        self.drag_and_drop(
            ingredient_locator, HomePageLocators.CONSTRUCTOR_DROP_ZONE
        )

    def get_ingredient_counter(self, name):
        """Возвращает значение счётчика ингредиента (или 0, если счётчика нет)."""
        locator = (
            By.XPATH,
            HomePageLocators.INGREDIENT_COUNTER_TEMPLATE.format(name=name),
        )
        try:
            text = self.wait_for_element_visible(locator, timeout=3).text
            return int(text)
        except Exception:
            return 0

    # Оформление заказа 
    @allure.step("Кликнуть по кнопке 'Оформить заказ'")
    def click_place_order(self):
        self.click(HomePageLocators.PLACE_ORDER_BUTTON)

    @allure.step("Дождаться появления номера заказа в окне")
    def wait_for_order_number(self, timeout=60):
        
        return self.wait_for_order_number_in_element(
            HomePageLocators.ORDER_MODAL_NUMBER, timeout
        )

    @allure.step("Создать заказ: добавить булку и оформить")
    def create_order(self, ingredient_name="Краторная булка N-200i"):
       
        self.close_modal_if_open()
        self.drag_ingredient_to_constructor(ingredient_name)
        self.click_place_order()
        order_number = self.wait_for_order_number()
        self.close_modal_if_open()
        return order_number
