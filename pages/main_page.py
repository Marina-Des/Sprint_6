import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Go to question')
    def goto_question(self, number):
        self.scroll_to_element(MainPageLocators.faq_question_link(number))


    @allure.step('Click on the question')
    def click_on_question (self, number):
        self.click_on_element(MainPageLocators.faq_question_link(number))


    @allure.step('Get text of the answer')
    def get_answer_text(self, number):
        return self.get_text_of_element(MainPageLocators.faq_answer_link(number))












