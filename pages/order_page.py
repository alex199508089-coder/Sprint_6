import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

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
        element = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.RENT_DATE_INPUT))
        element.click()
        element.clear()
        element.send_keys(date)
        # Подтверждаем ввод (иногда поле требует Enter)
        element.send_keys(Keys.RETURN)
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
        button = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.ORDER_BUTTON))
        self.driver.execute_script("arguments[0].click();", button)
        return self

    @allure.step("Подтвердить заказ в модальном окне")
    def confirm_order(self):
        button = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.CONFIRM_BUTTON))
        ActionChains(self.driver).move_to_element(button).click().perform()
        return self

    @allure.step("Проверить видимость сообщения об успешном создании заказа")
    def is_success_message_visible(self) -> bool:
        try:
            # Ищем любой элемент, содержащий текст "Заказ оформлен" (без учёта регистра)
            success_locator = (By.XPATH, "//*[contains(., 'Заказ оформлен') or contains(., 'заказ оформлен')]")
            self.wait.until(EC.presence_of_element_located(success_locator))
            return True
        except:
            return False