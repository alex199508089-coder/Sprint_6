from selenium.webdriver.common.by import By


class OrderPageLocators:
    FIRST_NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    LAST_NAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_STATION_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    RENT_DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD_CONTROL = (By.XPATH, "//div[contains(@class,'Dropdown-control')]")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//div[contains(@class,'Order_Buttons')]//button[text()='Заказать']")
    CONFIRM_BUTTON = (By.XPATH, "//div[contains(@class,'Order_Modal')]//button[normalize-space()='Да']")

    SUCCESS_MESSAGE = (By.XPATH,
                       "//*[contains(normalize-space(.), 'Заказ оформлен') or contains(normalize-space(.), 'заказ оформлен')]")
    RENTAL_PERIOD_OPTION_TEMPLATE = "//div[contains(@class,'Dropdown-option') and normalize-space()='{}']"
    COLOR_LABEL_TEMPLATE = "//label[@for='{}']"
    METRO_OPTION_TEMPLATE = "//div[contains(@class,'select-search__select')]//li//div[normalize-space()='{}']"