import allure
from selenium.webdriver.remote.webdriver import WebDriver
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.common.by import By

class OrderPage(BasePage):

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    @allure.step("Заполнить имя: {first_name}")
    def fill_first_name(self, first_name: str):
        self.fill(OrderPageLocators.FIRST_NAME_INPUT, first_name)
        return self

    @allure.step("Заполнить фамилию: {last_name}")
    def fill_last_name(self, last_name: str):
        self.fill(OrderPageLocators.LAST_NAME_INPUT, last_name)
        return self

    @allure.step("Заполнить адрес: {address}")
    def fill_address(self, address: str):
        self.fill(OrderPageLocators.ADDRESS_INPUT, address)
        return self

    @allure.step("Выбрать станцию метро: {station}")
    def fill_metro_station(self, station: str):
        self.click(OrderPageLocators.METRO_STATION_INPUT)
        self.fill(OrderPageLocators.METRO_STATION_INPUT, station)
        option_locator = (By.XPATH, OrderPageLocators.METRO_OPTION_TEMPLATE.format(station))
        self.click(option_locator)
        return self

    @allure.step("Заполнить телефон: {phone}")
    def fill_phone(self, phone: str):
        self.fill(OrderPageLocators.PHONE_INPUT, phone)
        return self

    @allure.step("Нажать кнопку «Далее»")
    def click_next(self):
        self.click(OrderPageLocators.NEXT_BUTTON)
        return self

    @allure.step("Заполнить дату аренды: {date}")
    def fill_rent_date(self, date: str):
        self.fill_and_press_enter(OrderPageLocators.RENT_DATE_INPUT, date)
        return self

    @allure.step("Выбрать срок аренды: {period}")
    def select_rental_period(self, period: str):
        self.click(OrderPageLocators.RENTAL_PERIOD_CONTROL)
        option_locator = (By.XPATH, OrderPageLocators.RENTAL_PERIOD_OPTION_TEMPLATE.format(period))
        self.click(option_locator)
        return self

    @allure.step("Выбрать цвет самоката: {color}")
    def select_color(self, color: str):
        locator = (By.XPATH, OrderPageLocators.COLOR_LABEL_TEMPLATE.format(color))
        self.click(locator)
        return self

    @allure.step("Заполнить комментарий: {comment}")
    def fill_comment(self, comment: str):
        self.fill(OrderPageLocators.COMMENT_INPUT, comment)
        return self


    @allure.step("Нажать кнопку «Заказать»")
    def click_order_button(self):
        self.click(OrderPageLocators.ORDER_BUTTON)
        return self

    @allure.step("Подтвердить заказ в модальном окне")
    def confirm_order(self):
        self.click(OrderPageLocators.CONFIRM_BUTTON)
        return self

    @allure.step("Проверить видимость сообщения об успешном создании заказа")
    def is_success_message_visible(self) -> bool:
        return self.is_visible(OrderPageLocators.SUCCESS_MESSAGE)