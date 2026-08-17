import allure
import pytest
from pages.main_page import MainPage



EXPECTED_ANSWERS = [
      "Сутки — 400 рублей. Оплата курьеру — наличными или картой.",
    "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.",
    "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.",
    "Только начиная с завтрашнего дня. Но скоро станем расторопнее.",
    "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.",
    "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.",
    "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.",
    "Да, обязательно. Всем самокатов! И Москве, и Московской области.",
]


@allure.feature("Вопросы о важном")
@allure.story("Соответствие вопроса и ответа")
class TestFaq:

    @allure.title("Проверка ответа для вопроса №{index}")
    @pytest.mark.parametrize("index, expected_answer", list(enumerate(EXPECTED_ANSWERS)), ids=lambda i: f"question_{i}")
    def test_faq_answer(self, driver, index, expected_answer):
        main_page = MainPage(driver)
        main_page.accept_cookie()
        main_page.click_question_by_index(index)
        actual_answer = main_page.get_answer_text_by_index(index)
        assert actual_answer == expected_answer, \
            f"Для вопроса №{index} ожидался ответ: '{expected_answer}', получен: '{actual_answer}'"