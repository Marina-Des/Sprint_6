
from selenium.webdriver.common.by import By


class OrderPageLocators:
    
# tenant's part
    inputs_tenant = (By.XPATH, '(//input[contains(@class, "Input_Input")])')

    input_name = (By.XPATH, '(//div[contains(@class, "Order_Form")]//input[contains(@class, "Input_Input")])[1]')
    input_surname = (By.XPATH, '(//div[contains(@class, "Order_Form")]//input[contains(@class, "Input_Input")])[2]')
    input_address = (By.XPATH, '(//div[contains(@class, "Order_Form")]//input[contains(@class, "Input_Input")])[3]')
    input_metro_station = (By.XPATH, '//div[contains(@class, "Order_Form")]//input[contains(@class, "select-search__input")]')
    button_metro_station = (By.XPATH, '//div[contains(@class, "Order_Form")]//*[contains(@class, "select-search__select")]//button[1]')
    input_phone_number = (By.XPATH, '(//div[contains(@class, "Order_Form")]//input[contains(@class, "Input_Input")])[4]')

    button_next = (By.XPATH, '//div[contains(@class, "Order_NextButton")]/button')


# rent part
    frame_order_content = (By.XPATH, '//div[contains(@class, "Order_Content")]')
    input_start_date = (By.XPATH, '//div[@class= "react-datepicker__input-container"]//input')
    input_duration = (By.XPATH, '//div[contains(@class, "Dropdown-root")]')
    input_color_black = (By.ID, 'black')
    input_color_grey = (By.ID, 'grey')
    input_comment_for_courier = (By.XPATH, '//div[contains(@class, "Order_Form")]//div[contains(@class, "Input_InputContainer")]//input')

    button_back = (By.XPATH, '//div[contains(@class, "Order_Buttons")]//button[contains(text(), "Назад")]')
    button_order = (By.XPATH, '//div[contains(@class, "Order_Buttons")]//button[contains(text(), "Заказать")]')


    @classmethod
    def input_duration_list_item(self, days):
        return By.XPATH, f'//div[contains(@class, "Dropdown-option")][{days}]'

# make order window
    modal_window_order_confirmation_question = (By.XPATH, '//div[contains(@class, "Modal")]')
    button_order_confirmation_no = (By.XPATH, '//div[contains(@class, "Modal")]//button[contains(text(), "Нет")]')
    button_order_confirmation_yes = (By.XPATH, '//div[contains(@class, "Modal")]//button[contains(text(), "Да")]')
    header_modal_window_order_confirmation = (By.XPATH, '//div[contains(text(), "Заказ оформлен")]')