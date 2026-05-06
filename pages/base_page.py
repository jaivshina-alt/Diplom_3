import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    DEFAULT_TIMEOUT = 10

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открыть страницу: {url}")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Дождаться появления элемента {locator}")
    def wait_for_element_visible(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Дождаться кликабельности элемента {locator}")
    def wait_for_element_clickable(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step("Дождаться исчезновения элемента {locator}")
    def wait_for_element_invisible(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step("Дождаться присутствия элемента {locator} в DOM")
    def wait_for_element_present(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    @allure.step("Дождаться, пока текст элемента {locator} не станет числом > {threshold}")
    def wait_for_text_to_be_number_above(self, locator, threshold, timeout=DEFAULT_TIMEOUT):
        
        def condition(_driver):
            try:
                element = WebDriverWait(_driver, 0).until(
                    EC.visibility_of_element_located(locator)
                )
                value = int(element.text)
                if value > threshold:
                    return value
                return False
            except Exception:
                return False

        return WebDriverWait(self.driver, timeout).until(condition)

    @allure.step("Дождаться появления номера заказа в элементе {locator}")
    def wait_for_order_number_in_element(self, locator, timeout=60):
        
        def condition(_driver):
            try:
                element = WebDriverWait(_driver, 0).until(
                    EC.visibility_of_element_located(locator)
                )
                text = element.text.strip()
                if text and text.isdigit() and len(text) >= 5:
                    return text
                return False
            except Exception:
                return False

        return WebDriverWait(self.driver, timeout).until(condition)

    @allure.step("Дождаться, пока в списке {list_css} появится элемент с текстом, содержащим '{search_text}'")
    def wait_for_text_in_list_via_js(self, list_css, search_text, timeout=60):
       
        js = """
        const lists = document.querySelectorAll(arguments[0]);
        for (const list of lists) {
            for (const item of list.querySelectorAll('li')) {
                if (item.textContent.includes(arguments[1])) {
                    return true;
                }
            }
        }
        return false;
        """

        def condition(_driver):
            return self._execute_script(js, list_css, search_text)

        try:
            WebDriverWait(self.driver, timeout, poll_frequency=2).until(condition)
            return True
        except Exception:
            return False

    @allure.step("Кликнуть по элементу {locator}")
    def click(self, locator):
        self.wait_for_element_clickable(locator).click()

    @allure.step("Ввести текст в элемент {locator}")
    def fill_input(self, locator, text):
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Получить текст элемента {locator}")
    def get_text(self, locator):
        return self.wait_for_element_visible(locator).text

    def is_element_visible(self, locator, timeout=DEFAULT_TIMEOUT):
        try:
            self.wait_for_element_visible(locator, timeout)
            return True
        except Exception:
            return False

    @allure.step("Перетащить элемент {source} на {target}")
    def drag_and_drop(self, source, target):
        
        source_element = self.wait_for_element_visible(source)
        target_element = self.wait_for_element_visible(target)

        script = """
        const src = arguments[0];
        const tgt = arguments[1];
        const dataTransfer = new DataTransfer();

        src.dispatchEvent(new DragEvent('dragstart', {bubbles: true, dataTransfer}));
        tgt.dispatchEvent(new DragEvent('dragenter', {bubbles: true, dataTransfer}));
        tgt.dispatchEvent(new DragEvent('dragover', {bubbles: true, dataTransfer}));
        tgt.dispatchEvent(new DragEvent('drop', {bubbles: true, dataTransfer}));
        src.dispatchEvent(new DragEvent('dragend', {bubbles: true, dataTransfer}));
        """
        self._execute_script(script, source_element, target_element)

    def _execute_script(self, script, *args):
        
        return self.driver.execute_script(script, *args)
