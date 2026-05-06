from selenium.webdriver.common.by import By


class FeedPageLocators:
   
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

    # Контейнер 'В работе'
    ORDER_IN_PROGRESS_LIST_CSS = 'ul[class*="OrderFeed_orderListReady"]'
