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
        self.driver.execute_script(script, source_element, target_element)