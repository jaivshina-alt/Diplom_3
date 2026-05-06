import allure

from urls import Urls
from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators


class FeedPage(BasePage):
  
    @allure.step("Открыть страницу 'Лента Заказов'")
    def open_feed_page(self):
        self.open(Urls.FEED_PAGE)

    def is_feed_heading_visible(self):
        return self.is_element_visible(FeedPageLocators.FEED_HEADING)

    @allure.step("Получить значение счетчика 'Выполнено за все время'")
    def get_done_all_time(self):
        return int(self.get_text(FeedPageLocators.DONE_ALL_TIME_COUNTER))

    @allure.step("Получить значение счетчика 'Выполнено за сегодня'")
    def get_done_today(self):
        return int(self.get_text(FeedPageLocators.DONE_TODAY_COUNTER))

    @allure.step("Дождаться обновления счетчика 'Выполнено за все время' (текущее: {previous_value})")
    def wait_until_done_all_time_increases(self, previous_value, timeout=30):
        return self.wait_for_text_to_be_number_above(
            FeedPageLocators.DONE_ALL_TIME_COUNTER, previous_value, timeout
        )

    @allure.step("Дождаться обновления счетчика 'Выполнено за сегодня' (текущее: {previous_value})")
    def wait_until_done_today_increases(self, previous_value, timeout=30):
        return self.wait_for_text_to_be_number_above(
            FeedPageLocators.DONE_TODAY_COUNTER, previous_value, timeout
        )

    @allure.step("Проверить, что заказ номер '{order_number}' появился в разделе 'В работе'")
    def is_order_in_progress(self, order_number, timeout=60):
        
        return self.wait_for_text_in_list_via_js(
            FeedPageLocators.ORDER_IN_PROGRESS_LIST_CSS,
            order_number,
            timeout,
        )
