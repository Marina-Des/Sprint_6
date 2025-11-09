import allure

from locators.header_locators import HeaderLocators
from pages.base_page import BasePage


class Header (BasePage):

    
    @allure.step('Click on scooter logo')
    def click_on_scooter_logo (self):
        self.click_on_element(HeaderLocators.logo_scooter)


    @allure.step('Click on Yandex logo')
    def click_on_yandex_logo (self):
        self.click_on_element(HeaderLocators.logo_yandex)
