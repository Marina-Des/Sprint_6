from selenium.webdriver.common.by import By


class MainPageLocators:

    order_button = (By.XPATH, '//div[contains(@class,"Home_FinishButton")]/button')

    faq_head =(By.XPATH, '//*[contains(text(), "Вопросы о важном")]')
    faq_qa = (By.XPATH, '//div[@class="accordion"]')

    @staticmethod
    def faq_question_link(number):
        return By.XPATH, f'//*[@id="accordion__heading-{number}"]'
    
    @staticmethod
    def faq_answer_link(number):
        return By.XPATH, f'//*[@id="accordion__panel-{number}"]'
    