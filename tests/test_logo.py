import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.main_page import MainPage


@allure.feature("Логотипы")
@allure.story("Переход по логотипам")
class TestLogo:

    @allure.title("Логотип «Самоката» ведёт на главную страницу")
    def test_scooter_logo_redirect(self, driver):
        main_page = MainPage(driver)
        main_page.accept_cookie()
        main_page.click_scooter_logo()

        assert main_page.get_current_url() == "https://qa-scooter.praktikum-services.ru/", \
            "После клика по логотипу Самоката не открылась главная страница"

    @allure.title("Логотип Яндекса открывает Дзен в новой вкладке")
    def test_yandex_logo_redirect_to_dzen(self, driver):
        main_page = MainPage(driver)
        main_page.accept_cookie()
        main_page.click_yandex_logo()

        # Ожидаем появления новой вкладки
        WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))

        original_window = driver.current_window_handle
        new_window = [window for window in driver.window_handles if window != original_window][0]
        driver.switch_to.window(new_window)

        # Ждём редирект на dzen.ru
        WebDriverWait(driver, 10).until(EC.url_contains("dzen.ru"))

        assert "dzen.ru" in driver.current_url, \
            "После клика по логотипу Яндекса не открылся Дзен"