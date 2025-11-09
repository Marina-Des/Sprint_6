import pytest
import allure

from pages.main_page import MainPage
from urls import Urls
from data import Questions


class TestFAQs:

    @allure.title('Проверка списка вопросов в разделе "Вопросы о важном"')
    @allure.description('Последовательно нажимаем на каждый вопрос и проверяем, что появляется определенный текст. Тексты ответов в файле data.')
    @pytest.mark.parametrize ('question_num,answer_text', Questions.answers)
    def test_answer_opening_and_text (self, question_num, answer_text, firefox_create_close):
        driver = firefox_create_close
        mp=MainPage(driver)
        driver.get(Urls.main_page)
        mp.goto_question(question_num)
        mp.click_on_question(question_num)
        fact_text = mp.get_answer_text(question_num)
        
        assert (fact_text == answer_text)


"""
Тестовые сценарии
    1. Выпадающий список в разделе «Вопросы о важном». Тебе нужно проверить: когда нажимаешь на стрелочку, открывается соответствующий текст. Важно написать отдельный тест на каждый вопрос.
"""