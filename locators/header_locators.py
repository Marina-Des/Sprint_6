from selenium.webdriver.common.by import By


class HeaderLocators:

    logo_scooter = (By.XPATH, '//a[contains(@class, "Header_LogoScooter")]')
    logo_yandex = (By.XPATH, '//a[contains(@class, "Header_LogoYandex")]')

    order_button = (By.XPATH, '//div[contains(@class,"Header_Nav")]/button')
