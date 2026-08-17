import allure
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    @allure.step("Кликнуть по элементу {locator}")
    def click(self, locator: tuple):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.click()

    @allure.step("Заполнить поле {locator} текстом: {text}")
    def fill(self, locator: tuple, text: str):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.clear()
        element.send_keys(text)

    @allure.step("Получить текст элемента {locator}")
    def get_text(self, locator: tuple) -> str:
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    @allure.step("Проверить видимость элемента {locator}")
    def is_visible(self, locator: tuple, timeout: int = 15) -> bool:
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False

    @allure.step("Получить все элементы по локатору {locator} (присутствие)")
    def find_elements(self, locator: tuple) -> list[WebElement]:
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step("Ожидание видимости элемента")
    def wait_for_element_visible(self, element: WebElement) -> WebElement:
        return self.wait.until(EC.visibility_of(element))

    @allure.step("Ожидание появления текста в элементе")
    def wait_for_element_text(self, element: WebElement) -> str:
        return self.wait.until(lambda d: element.text if element.text else False)

    @allure.step("Кликнуть по элементу с помощью JavaScript")
    def click_element_with_js(self, element: WebElement):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Установить значение {value} через JavaScript в элемент {locator}")
    def set_value_with_js(self, locator: tuple, value: str):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script(
            f"arguments[0].value = '{value}';"
            "arguments[0].dispatchEvent(new Event('input', { bubbles: true }));"
            "arguments[0].dispatchEvent(new Event('change', { bubbles: true }));",
            element
        )

    @allure.step("Получить текст элемента (WebElement)")
    def get_text_of_element(self, element: WebElement) -> str:
        return element.text

    @allure.step("Ожидание появления {expected_count} окон")
    def wait_for_windows_count(self, expected_count: int):
        self.wait.until(EC.number_of_windows_to_be(expected_count))

    @allure.step("Переключиться на новое окно (отличное от текущего)")
    def switch_to_new_window(self):
        current = self.driver.current_window_handle
        for handle in self.driver.window_handles:
            if handle != current:
                self.driver.switch_to.window(handle)
                return handle
        return None

    @allure.step("Заполнить поле {locator} текстом и нажать Enter")
    def fill_and_press_enter(self, locator: tuple, text: str):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        element.clear()
        element.send_keys(text)
        element.send_keys(Keys.RETURN)

    @allure.step("Получить текст элемента с ожиданием появления текста")
    def get_text_of_element_with_wait(self, element: WebElement) -> str:
        self.wait.until(lambda d: element.get_attribute("textContent").strip())
        return element.get_attribute("textContent").strip()


    @allure.step("Кликнуть по элементу (WebElement) с прокруткой и обычным кликом")
    def click_element(self, element: WebElement):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.click()

    @allure.step("Получить текущий URL")
    def get_current_url(self) -> str:
        return self.driver.current_url

    @allure.step("Открыть URL {url}")
    def open_url(self, url: str):
        self.driver.get(url)