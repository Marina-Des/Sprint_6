import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    @allure.step("Инициализация экземпляра класса BasePage")
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Подождать видимости элемента с переданным локатором")
    def wait_for_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step("Перейти к элементу с переданным локатором")
    def scroll_to_element(self, locator, timeout=10):
        element = self.wait_for_element(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Кликнуть на элемент с переданным локатором")
    def click_on_element(self, locator, timeout=10):
        element = self.wait_for_element(locator, timeout)
        element.click()

    @allure.step("Вставить переданное значение в элемент с переданным локатором")
    def send_keys_to_input(self, locator, keys, timeout=10):
        element = self.wait_for_element(locator, timeout)
        element.clear()
        element.send_keys(keys)


    @allure.step("Получить текст элемента с переданным локатором")
    def get_text_of_element(self, locator, timeout=10):
        element = self.wait_for_element(locator, timeout)
        return element.text

    @allure.step("Подождать и проверить, что элемент с переданным локатором стал виден")
    def check_element_is_visible_on_the_page(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    

    @allure.step("Вернуть текущий url драйвера")
    def get_current_url (self, driver):
        return driver.current_url




