import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.order_page import OrderPage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):

     def __init__(self, driver: WebDriver):
        super().__init__(driver)

     @allure.step("Принять cookie-баннер")
     def accept_cookie(self):
        try:
            cookie = self.wait.until(EC.element_to_be_clickable(MainPageLocators.COOKIE_BUTTON))
            cookie.click()
        except:
            pass
        return self

     @allure.step("Нажать кнопку «Заказать» вверху страницы")
     def click_top_order_button(self):
        self.click(MainPageLocators.TOP_ORDER_BUTTON)
        return OrderPage(self.driver)

     @allure.step("Нажать кнопку «Заказать» внизу страницы")
     def click_bottom_order_button(self):
        self.click(MainPageLocators.BOTTOM_ORDER_BUTTON)
        return OrderPage(self.driver)

     @allure.step("Получить все вопросы")
     def get_all_questions(self):
        return self.wait.until(EC.visibility_of_all_elements_located(MainPageLocators.QUESTION_BUTTONS))

     @allure.step("Получить текст ответа с индексом {index}")
     def get_answer_text_by_index(self, index: int) -> str:
         answers = self.find_elements(MainPageLocators.ANSWER_PANELS)
         return self.get_text_of_element_with_wait(answers[index])

     @allure.step("Кликнуть по вопросу с индексом {index}")
     def click_question_by_index(self, index: int):
         questions = self.get_all_questions()
         self.click_element_with_js(questions[index])
         return self

     @allure.step("Получить текст ответа с индексом {index}")
     def get_answer_text_by_index(self, index: int) -> str:
         answers = self.find_elements(MainPageLocators.ANSWER_PANELS)
         element = answers[index]
         self.wait_for_element_text(element)
         return element.text


     @allure.step("Кликнуть по логотипу «Самоката»")
     def click_scooter_logo(self):
        self.click(MainPageLocators.SCOOTER_LOGO)
        return self

     @allure.step("Кликнуть по логотипу Яндекса")
     def click_yandex_logo(self):
        self.click(MainPageLocators.YANDEX_LOGO)
        return self

     @allure.step("Ожидание, что URL содержит {partial_url}")
     def wait_for_url_contains(self, partial_url: str):
         self.wait.until(EC.url_contains(partial_url))

     @allure.step("Ожидание открытия новой вкладки (2 окна) и переключение на неё")
     def switch_to_new_tab(self):
        self.wait_for_windows_count(2)
        self.switch_to_new_window()
        return self

     def get_current_url(self) -> str:
        return super().get_current_url()