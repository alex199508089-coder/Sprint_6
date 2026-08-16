import allure
import pytest
from datetime import date, timedelta
from pages.main_page import MainPage


RENT_DATE = (date.today() + timedelta(days=3)).strftime("%d.%m.%Y")

ORDER_DATA = [
    {
        "entry_point": "top",
        "first_name": "Иван",
        "last_name": "Петров",
        "address": "Москва, ул. Ленина, 1",
        "metro_station": "Черкизовская",
        "phone": "+79990001122",
        "rent_date": RENT_DATE,
        "rental_period": "сутки",
        "color": "black",
        "comment": "Позвонить за час"
    },
    {
        "entry_point": "bottom",
        "first_name": "Анна",
        "last_name": "Смирнова",
        "address": "Москва, ул. Мира, 5",
        "metro_station": "Сокольники",
        "phone": "+79993334455",
        "rent_date": RENT_DATE,
        "rental_period": "трое суток",
        "color": "grey",
        "comment": "Оставить у двери"
    },
]


@allure.feature("Заказ самоката")
@allure.story("Позитивный сценарий заказа")
class TestOrder:

    @allure.title("Успешное оформление заказа через {order_data[entry_point]} кнопку")
    @pytest.mark.parametrize("order_data", ORDER_DATA, ids=lambda d: f"entry_{d['entry_point']}")
    def test_order_flow(self, driver, order_data):
        main_page = MainPage(driver)
        main_page.accept_cookie()

        if order_data["entry_point"] == "top":
            order_page = main_page.click_top_order_button()
        else:
            order_page = main_page.click_bottom_order_button()

        order_page.fill_first_name(order_data["first_name"])
        order_page.fill_last_name(order_data["last_name"])
        order_page.fill_address(order_data["address"])
        order_page.fill_metro_station(order_data["metro_station"])
        order_page.fill_phone(order_data["phone"])
        order_page.click_next()

        order_page.fill_rent_date(order_data["rent_date"])
        order_page.select_rental_period(order_data["rental_period"])
        order_page.select_color(order_data["color"])
        order_page.fill_comment(order_data["comment"])
        order_page.click_order_button()
        order_page.confirm_order()

        assert order_page.is_success_message_visible(), "Сообщение об успешном создании заказа не появилось"
