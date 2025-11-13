import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):

    @allure.step("Ввести переданное значение в поле ввода имени")
    def set_name (self, name):
        self.send_keys_to_input(OrderPageLocators.input_name, name)


    @allure.step("Ввести переданное значение в поле ввода фамилии")
    def set_surname (self, surname):
        self.send_keys_to_input(OrderPageLocators.input_surname, surname)


    @allure.step("Ввести переданное значение в поле ввода адреса")
    def set_address (self, address):
        self.send_keys_to_input(OrderPageLocators.input_address, address)


    @allure.step("Ввести переданное значение в поле ввода станции метро и нажать кнопку при наличии совпадения в списке станций")
    def set_metro_station (self, metro_station):
        self.send_keys_to_input(OrderPageLocators.input_metro_station, metro_station)
        self.click_on_element(OrderPageLocators.button_metro_station)


    @allure.step("Ввести переданное значение в поле ввода номера телефона")
    def set_phone_number (self, phone_number):
        self.send_keys_to_input(OrderPageLocators.input_phone_number, phone_number)


    @allure.step("Заполнить все поля формы ввода персональных данных")
    def fill_in_credentials (self, name, surname, address, metro_station, phone):
        self.set_name(name)
        self.set_surname(surname)
        self.set_address(address)
        self.set_metro_station(metro_station)
        self.set_phone_number(phone)

    @allure.step("Нажать на кнопку Далее на форме ввода персональных данных")
    def click_next_button (self):
        self.click_on_element(OrderPageLocators.button_next)


    @allure.step("Ввести переданное значение в поле ввода даты и кликнуть вне поля ввода")
    def set_start_date (self, date):
        self.send_keys_to_input(OrderPageLocators.input_start_date, date)
        self.click_on_element(OrderPageLocators.frame_order_content)


    @allure.step("Кликнуть на поле ввода длительности аренды и из выпадающего списка выбрать переданное значение")
    def set_duration (self, duration):
        self.click_on_element(OrderPageLocators.input_duration)
        self.click_on_element(OrderPageLocators.input_duration_list_item(duration))


    @allure.step("Поставить галочки напротив цветов, которым было передано значение True")
    def set_color (self, black, grey):
        if black:
            self.click_on_element(OrderPageLocators.input_color_black)
        if grey:
            self.click_on_element(OrderPageLocators.input_color_grey)


    @allure.step("Ввести переданное значение в форму ввода комментария для курьера")
    def set_comment_for_courier (self, comment):
        self.send_keys_to_input(OrderPageLocators.input_comment_for_courier, comment)


    @allure.step("Заполнить все поля формы ввода деталей аренды")
    def fill_in_rent_details (self, date, duration, black, grey, comment):
        self.set_start_date(date)
        self.set_duration(duration)
        self.set_color(black, grey)
        self.set_comment_for_courier(comment)


    @allure.step("Нажать на кнопку Назад на форме ввода деталей аренды")
    def click_back_button (self):
        self.click_on_element(OrderPageLocators.button_back)


    @allure.step("Нажать на кнопку Заказать на форме ввода деталей аренды")
    def click_order_button (self):
        self.click_on_element(OrderPageLocators.button_order)


    @allure.step("Подождать появления формы подтверждения заказа")
    def wait_for_modal_window_order_confirmation (self):
        self.wait_for_element(OrderPageLocators.modal_window_order_confirmation_question)


    @allure.step("Нажать на кнопку Да в форме подтверждения заказа")
    def click_on_button_order_confirmation_yes (self):
        self.click_on_element(OrderPageLocators.button_order_confirmation_yes)


    @allure.step("Нажать на кнопку Нет в форме подтверждения заказа")
    def click_on_button_order_confirmation_no (self):
        self.click_on_element(OrderPageLocators.button_order_confirmation_no)


    @allure.step("Проверить, что появилось окно подтверждения заказа")
    def check_order_confirmation_message_emersion (self):
        try:
            el = self.wait_for_element(OrderPageLocators.header_modal_window_order_confirmation)
            return True
        except Exception:
            return False