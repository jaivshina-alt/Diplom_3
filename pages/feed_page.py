import time

import allure
from selenium.webdriver.common.by import By

from urls import Urls
from pages.base_page import BasePage


class FeedPage(BasePage):
    
    FEED_HEADING = (By.XPATH, "//h1[text()='Лента заказов']")

    DONE_ALL_TIME_COUNTER = (
        By.XPATH,
        "//p[text()='Выполнено за все время:']"
        "/following-sibling::p[contains(@class, 'OrderFeed_number')]",
    )
    DONE_TODAY_COUNTER = (
        By.XPATH,
        "//p[text()='Выполнено за сегодня:']"
        "/following-sibling::p[contains(@class, 'OrderFeed_number')]",
    )

    @allure.step("Открыть страницу 'Лента Заказов'")
    def open_feed_page(self):
        self.open(Urls.FEED_PAGE)

    def is_feed_heading_visible(self):
        return self.is_element_visible(self.FEED_HEADING)

    @allure.step("Получить значение счетчика 'Выполнено за все время'")
    def get_done_all_time(self):
        return int(self.get_text(self.DONE_ALL_TIME_COUNTER))

    @allure.step("Получить значение счетчика 'Выполнено за сегодня'")
    def get_done_today(self):
        return int(self.get_text(self.DONE_TODAY_COUNTER))

    @allure.step("Дождаться обновления счетчика 'Выполнено за все время' (текущее: {previous_value})")
    def wait_until_done_all_time_increases(self, previous_value, total_wait=30, poll_interval=2):
        return self._wait_for_counter_above(
            self.DONE_ALL_TIME_COUNTER, previous_value, total_wait, poll_interval
        )

    @allure.step("Дождаться обновления счетчика 'Выполнено за сегодня' (текущее: {previous_value})")
    def wait_until_done_today_increases(self, previous_value, total_wait=30, poll_interval=2):
        return self._wait_for_counter_above(
            self.DONE_TODAY_COUNTER, previous_value, total_wait, poll_interval
        )

    def _wait_for_counter_above(self, locator, previous_value, total_wait, poll_interval):
        deadline = time.time() + total_wait
        current_value = previous_value

        while time.time() < deadline:
            try:
                current_value = int(self.get_text(locator))
                if current_value > previous_value:
                    return current_value
            except Exception:
                pass
            time.sleep(poll_interval)

        return current_value

    @allure.step("Проверить, что заказ номер '{number}' появился в разделе 'В работе'")
    def is_order_in_progress(self, number, total_wait=30, poll_interval=2):
        
        js = """
        const lists = document.querySelectorAll(
            'ul[class*="OrderFeed_orderListReady"]'
        );
        for (const list of lists) {
            for (const item of list.querySelectorAll('li')) {
                if (item.textContent.includes(arguments[0])) {
                    return true;
                }
            }
        }
        return false;
        """

        deadline = time.time() + total_wait
        while time.time() < deadline:
            if self.driver.execute_script(js, number):
                return True
            time.sleep(poll_interval)

        return False
