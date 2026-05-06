import allure

from pages.home_page import HomePage
from pages.feed_page import FeedPage


@allure.epic("Stellar Burgers UI")
@allure.feature("Лента заказов")
class TestOrders:
   
    @allure.title("После создания заказа его номер появляется в разделе 'В работе'")
    def test_new_order_appears_in_progress(self, logged_in_driver):
        home_page = HomePage(logged_in_driver)
        order_number = home_page.create_order()

        feed_page = FeedPage(logged_in_driver)
        feed_page.open_feed_page()

        assert feed_page.is_order_in_progress(order_number), (
            f"Номер заказа {order_number} не появился в разделе 'В работе'"
        )

    @allure.title("Счетчик 'Выполнено за все время' увеличивается после нового заказа")
    def test_done_all_time_counter_increases(self, logged_in_driver):
        feed_page = FeedPage(logged_in_driver)
        feed_page.open_feed_page()

        with allure.step("Получаем значение счетчика до создания заказа"):
            counter_before = feed_page.get_done_all_time()

        with allure.step("Создаем новый заказ"):
            home_page = HomePage(logged_in_driver)
            home_page.click_constructor_tab()
            home_page.create_order()

        with allure.step("Возвращаемся в Ленту заказов и ждем обновления счетчика"):
            feed_page.open_feed_page()
            counter_after = feed_page.wait_until_done_all_time_increases(counter_before)

        assert counter_after > counter_before, (
            f"Счетчик 'Выполнено за все время' не увеличился: "
            f"было {counter_before}, стало {counter_after}"
        )

    @allure.title("Счетчик 'Выполнено за сегодня' увеличивается после нового заказа")
    def test_done_today_counter_increases(self, logged_in_driver):
        feed_page = FeedPage(logged_in_driver)
        feed_page.open_feed_page()

        with allure.step("Получаем значение счетчика до создания заказа"):
            counter_before = feed_page.get_done_today()

        with allure.step("Создаем новый заказ"):
            home_page = HomePage(logged_in_driver)
            home_page.click_constructor_tab()
            home_page.create_order()

        with allure.step("Возвращаемся в Ленту заказов и ждем обновления счетчика"):
            feed_page.open_feed_page()
            counter_after = feed_page.wait_until_done_today_increases(counter_before)

        assert counter_after > counter_before, (
            f"Счетчик 'Выполнено за сегодня' не увеличился: "
            f"было {counter_before}, стало {counter_after}"
        )
