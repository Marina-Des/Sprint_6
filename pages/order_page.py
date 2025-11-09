import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):


    def __init__ (self, driver):
        self.driver = driver



    def set_name (self, name):
        self.send_keys_to_input(OrderPageLocators.input_name, name)


    def set_surname (self, surname):
        self.send_keys_to_input(OrderPageLocators.input_surname, surname)


    def set_address (self, address):
        self.send_keys_to_input(OrderPageLocators.input_address, address)


    def set_metro_station (self, metro_station):
        self.send_keys_to_input(OrderPageLocators.input_metro_station, metro_station)
        self.click_on_element(OrderPageLocators.button_metro_station)


    def set_phone_number (self, phone_number):
        self.send_keys_to_input(OrderPageLocators.input_phone_number, phone_number)


    def fill_in_credentials (self, name, surname, address, metro_station, phone):
        self.set_name(name)
        self.set_surname(surname)
        self.set_address(address)
        self.set_metro_station(metro_station)
        self.set_phone_number(phone)


    def click_next_button (self):
        self.click_on_element(OrderPageLocators.button_next)


    def set_start_date (self, date):
        self.send_keys_to_input(OrderPageLocators.input_start_date, date)
        self.click_on_element(OrderPageLocators.frame_order_content)


    def set_duration (self, duration):
        self.click_on_element(OrderPageLocators.input_duration)
        self.click_on_element(OrderPageLocators.input_duration_list_item(duration))


    def set_color (self, black, grey):
        if black:
            self.click_on_element(OrderPageLocators.input_color_black)
        if grey:
            self.click_on_element(OrderPageLocators.input_color_grey)

    def set_comment_for_courier (self, comment):
        self.send_keys_to_input(OrderPageLocators.input_comment_for_courier, comment)


    def fill_in_rent_details (self, date, duration, black, grey, comment):
        self.set_start_date(date)
        self.set_duration(duration)
        self.set_color(black, grey)
        self.set_comment_for_courier(comment)


    def click_back_button (self):
        self.click_on_element(OrderPageLocators.button_back)


    def click_order_button (self):
        self.click_on_element(OrderPageLocators.button_order)


    def wait_for_modal_window_order_confirmation (self):
        self.wait_for_element(OrderPageLocators.modal_window_order_confirmation_question)


    def click_on_button_order_confirmation_yes (self):
        self.click_on_element(OrderPageLocators.button_order_confirmation_yes)

    def click_on_button_order_confirmation_no (self):
        self.click_on_element(OrderPageLocators.button_order_confirmation_no)

    def check_order_confirmation_message_emersion (self):
        try:
            el = self.wait_for_element(OrderPageLocators.header_modal_window_order_confirmation)
            return True
        except Exception:
            return False