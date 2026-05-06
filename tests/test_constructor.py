import allure

from pages.home_page import HomePage


@allure.epic("Stellar Burgers UI")
@allure.feature("Конструктор бургера")
class TestConstructor:

    @allure.title("Клик по ингредиенту открывает окно с деталями")
    def test_click_ingredient_opens_modal(self, driver):
        home_page = HomePage(driver)
        home_page.open_home_page()

        home_page.click_first_ingredient()

        assert home_page.is_ingredient_modal_visible(), (
            "Окно с деталями ингредиента не открылось"
        )

    @allure.title("Окно с деталями ингредиента закрывается кликом по крестику")
    def test_close_ingredient_modal_by_cross(self, driver):
        home_page = HomePage(driver)
        home_page.open_home_page()
        home_page.click_first_ingredient()

        home_page.close_ingredient_modal()

        assert home_page.is_ingredient_modal_invisible(), (
            "Окно с деталями ингредиента не закрылось после клика на крестик"
        )

    @allure.title("Счетчик ингредиента увеличивается при добавлении в заказ")
    def test_ingredient_counter_increases_when_added(self, driver):
       
        ingredient_name = "Краторная булка N-200i"

        home_page = HomePage(driver)
        home_page.open_home_page()

        with allure.step("Получаем счетчик до добавления"):
            counter_before = home_page.get_ingredient_counter(ingredient_name)

        home_page.drag_ingredient_to_constructor(ingredient_name)

        with allure.step("Получаем счетчик после добавления"):
            counter_after = home_page.get_ingredient_counter(ingredient_name)

        assert counter_after > counter_before, (
            f"Счетчик ингредиента не увеличился: было {counter_before}, "
            f"стало {counter_after}"
        )
