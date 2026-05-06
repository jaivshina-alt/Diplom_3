from selenium.webdriver.common.by import By


class HomePageLocators:

    # Шапка сайта
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")
    CONSTRUCTOR_TAB = (By.XPATH, "//p[text()='Конструктор']")
    FEED_TAB = (By.XPATH, "//p[text()='Лента Заказов']")

    # Заголовок страницы 'Лента заказов'
    FEED_HEADING = (By.XPATH, "//h1[text()='Лента заказов']")

    # Ингредиенты
    ANY_INGREDIENT = (By.CSS_SELECTOR, '[class*="BurgerIngredient_ingredient"]')
    INGREDIENT_BY_NAME_TEMPLATE = "//p[text()='{name}']/ancestor::a"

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

    # Номер заказа в окне после оформления
    ORDER_MODAL_NUMBER = (By.CSS_SELECTOR, 'h2[class*="Modal_modal__title"]')

    # Счетчик ингредиента
    INGREDIENT_COUNTER_TEMPLATE = (
        "//p[text()='{name}']/ancestor::a"
        "//p[contains(@class, 'counter_counter__num')]"
    )
