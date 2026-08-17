import allure
from pages.main_page import MainPage
from utils.constants import BASE_URL, DZEN_URL


@allure.feature("Логотипы")
@allure.story("Переход по логотипам")
class TestLogo:

    @allure.title("Логотип «Самоката» ведёт на главную страницу")
    def test_scooter_logo_redirect(self, driver):
        main_page = MainPage(driver)
        main_page.accept_cookie()
        main_page.click_scooter_logo()

        assert main_page.get_current_url() == BASE_URL

    @allure.title("Логотип Яндекса открывает Дзен в новой вкладке")
    def test_yandex_logo_redirect_to_dzen(self, driver):
        main_page = MainPage(driver)  # <-- добавить эту строку
        main_page.accept_cookie()
        main_page.click_yandex_logo()
        main_page.switch_to_new_tab()
        main_page.wait_for_url_contains(DZEN_URL)

        assert DZEN_URL in main_page.get_current_url()

