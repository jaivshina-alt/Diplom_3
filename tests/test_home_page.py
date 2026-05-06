import allure

from pages.home_page import HomePage
from pages.login_page import LoginPage


@allure.epic("Stellar Burgers UI")
@allure.feature("Главная страница")
class TestHomePage:
    
    @allure.title("Главная страница открывается и отображает конструктор")
    def test_home_page_opens_and_shows_constructor(self, driver):
        home_page = HomePage(driver)
        home_page.open_home_page()

        assert home_page.is_constructor_heading_visible(), (
            "Заголовок 'Соберите бургер' не отображается на главной странице"
        )

    @allure.title("Клик по 'Личный Кабинет' ведёт на страницу логина")
    def test_click_personal_account_redirects_to_login(self, driver):
        home_page = HomePage(driver)
        home_page.open_home_page()

        home_page.click_personal_account()

        login_page = LoginPage(driver)
        assert login_page.is_login_heading_visible(), (
            "После клика на 'Личный Кабинет' страница логина не открылась"
        )

    @allure.title("Клик по вкладке 'Конструктор' возвращает на главную")
    def test_click_constructor_tab_returns_to_main(self, driver):
        home_page = HomePage(driver)
        home_page.open_home_page()
        home_page.click_personal_account()

        home_page.click_constructor_tab()

        assert home_page.is_constructor_heading_visible(), (
            "Клик по 'Конструктор' не вернул на главную страницу"
        )

    @allure.title("Клик по 'Лента Заказов' открывает ленту заказов")
    def test_click_feed_tab_opens_feed(self, driver):
        home_page = HomePage(driver)
        home_page.open_home_page()

        home_page.click_feed_tab()

        assert home_page.is_feed_heading_visible(), (
            "После клика на 'Лента Заказов' заголовок ленты не отображается"
        )
