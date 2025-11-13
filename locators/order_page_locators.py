
from selenium.webdriver.common.by import By


class OrderPageLocators:
    
# tenant's part
    inputs_tenant = (By.XPATH, '(//input[contains(@class, "Input_Input")])')
    input_name = (By.XPATH, '//div[contains(@class, "Order_Form")]//input[contains(@placeholder, "Имя")]')
    input_surname = (By.XPATH, '//div[contains(@class, "Order_Form")]//input[contains(@placeholder, "Фамилия")]')
    input_address = (By.XPATH, '//div[contains(@class, "Order_Form")]//input[contains(@placeholder, "Адрес")]')
    input_metro_station = (By.XPATH, '//div[contains(@class, "Order_Form")]//input[contains(@placeholder, "метро")]')

    # Твой комментарий: Необходимо исправить здесь и далее: не стоит использовать в локаторах путь от рута, абсолютный путь или индексы элемента. Это делает локатор очень хрупким

    # Исправила. НО! Тут у меня вопрос и комментарий: 
    
    # ВОПРОС: а что более хрупкое - структура формы заказа (а локаторы индексируются именно внутри нее) или поиск по плейсхолдерам, которые могут меняться за секунды? Как это обычно бывает?

    button_metro_station = (By.XPATH, '//div[contains(@class, "Order_Form")]//*[contains(@class, "select-search__select")]//button[1]')
    
    # КОММЕНТАРИЙ: в локаторе button_metro_station нельзя обойтись без индекса. При вводе названия станции в input появляется выпадающий список, в котором искомая станция на первом месте, и по ней надо кликнуть, чтобы значение было принято. Конструкцией //button[contains(text(), "station_name")] кнопка не ищется, li тоже. Других вариантов я придумать не могу. Если здесь индекс тоже не подходит, подскажи, пожалуйста, как это изменить. 

    input_phone_number = (By.XPATH, '//div[contains(@class, "Order_Form")]//input[contains(@placeholder, "Телефон")]')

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