
import pytest
import allure
from data import Credentials, RentDetails
from urls import Urls

from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators
from pages.header import Header
from locators.header_locators import HeaderLocators
from pages.order_page import OrderPage
from locators.order_page_locators import OrderPageLocators



class TestScooterOrder:

    @allure.title('Флоу позитивного сценария создания заказа с двумя наборами данных и двумя точками входа')
    @allure.description('Сценарий теста: нажатие кнопки "заказать", заполнение формы персональных данных, заполнение формы деталей аренды, подтверждение заказа на всплывающем окне и получение сообщения о создании заказа.')
    @pytest.mark.parametrize('entrance_point,credentials,rent_details',[
        [HeaderLocators.order_button, Credentials.credentials_1, RentDetails.rent_details_1],
        [MainPageLocators.order_button, Credentials.credentials_2, RentDetails.rent_details_2]
        ])
    def test_order_flow(self, entrance_point, credentials, rent_details, firefox_create_close):
        driver=firefox_create_close
        driver.get(Urls.main_page)
        op = OrderPage(driver)
        mp = MainPage(driver)
        
        mp.scroll_to_element(entrance_point)
        mp.click_on_element(entrance_point)

        op.fill_in_credentials(
            credentials.get('name'), 
            credentials.get('surname'), 
            credentials.get('address'), 
            credentials.get('metro_station'), 
            credentials.get('phone_number'))
        
        op.click_next_button()

        op.fill_in_rent_details(
            rent_details.get('start_date'), 
            rent_details.get('duration'), 
            rent_details.get('color_black'), 
            rent_details.get('color_grey'), 
            rent_details.get('comment'))

        op.click_order_button()

        op.wait_for_modal_window_order_confirmation()
        op.click_on_button_order_confirmation_no()

        op.click_order_button()

        op.wait_for_modal_window_order_confirmation()
        op.click_on_button_order_confirmation_yes()

        assert op.check_order_confirmation_message_emersion()


    @allure.title('Проверка нажатия на логотип Самоката')
    @allure.description('Переходим на страницу заказа, нажимаем на логотип Самоката и проверяем, что перешли на главную страницу Самоката.')
    def test_click_samokat_logo_goto_main_page(self, firefox_create_close):
        driver=firefox_create_close
        driver.get(Urls.order_page)
        header = Header(driver)
        header.click_on_scooter_logo()

        assert (driver.current_url == Urls.main_page)


    @allure.title('Проверка нажатия на логотип Яндекса')
    @allure.description('Переходим на страницу заказа, нажимаем на логотип Яндекса и проверяем, что перешли на страницу Дзена.')
    def test_click_yandex_logo_goto_dzen_page (self, firefox_create_close):
        driver=firefox_create_close
        driver.get(Urls.order_page)
        header = Header(driver)
        header.click_on_yandex_logo()

        assert (Urls.dzen_page in driver.current_url)











"""
Заказ самоката. Нужно проверить весь флоу позитивного сценария с двумя наборами данных. Проверить точки входа в сценарий, их две: кнопка «Заказать» вверху страницы и внизу.

Из чего состоит позитивный сценарий:
    1. Нажать кнопку «Заказать». На странице две кнопки заказа.
    2. Заполнить форму заказа.
    3. Проверить, что появилось всплывающее окно с сообщением об успешном создании заказа.
    4. Проверить: если нажать на логотип «Самоката», попадёшь на главную страницу «Самоката».
    5. Проверить: если нажать на логотип Яндекса, в новом окне через редирект откроется главная страница Дзена.
    6. Нужно написать тесты с разными данными: минимум два набора. Какие именно данные использовать — на твоё усмотрение. Сценарий общий, несмотря на разные точки входа: не нужно дважды тестировать каждую из них.

"""