import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):


    @allure.step("Перейти к вопросу с переданным номером")
    def goto_question(self, number):
        self.scroll_to_element(MainPageLocators.faq_question_link(number))


    @allure.step('Кликнуть на вопрос с переданным номером')
    def click_on_question (self, number):
        self.click_on_element(MainPageLocators.faq_question_link(number))


    @allure.step('Получить текст ответа на вопрос с переданным номером')
    def get_answer_text(self, number):
        return self.get_text_of_element(MainPageLocators.faq_answer_link(number))












