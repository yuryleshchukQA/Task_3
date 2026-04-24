import allure
from urllib.parse import urlparse

from data import URL_LOGIN, URL_MAIN


@allure.suite("Основной функционал конструктора")
class TestConstructorMain:
    @allure.title("Переход в «Конструктор» из шапки")
    def test_header_navigate_to_constructor(self, driver, pages):
        pages.header.open(URL_MAIN)
        pages.header.wait_main_page_ready()
        pages.header.go_to_feed()
        pages.header.go_to_constructor()
        assert urlparse(driver.current_url).path in ("", "/")

    @allure.title("Переход в «Ленту заказов» из шапки")
    def test_header_navigate_to_feed(self, driver, pages):
        pages.header.open(URL_MAIN)
        pages.header.wait_main_page_ready()
        pages.header.go_to_feed()
        assert "/feed" in driver.current_url

    @allure.title("Клик по ингредиенту открывает модальное окно с деталями")
    def test_ingredient_click_opens_details_modal(self, pages):
        pages.constructor.open(URL_MAIN)
        pages.header.wait_main_page_ready()
        pages.constructor.open_first_ingredient_card()
        pages.constructor.wait_ingredient_modal_visible()
        assert "Детали ингредиента" in pages.constructor.ingredient_modal_heading_text()

    @allure.title("Закрытие окна деталей ингредиента по крестику")
    def test_ingredient_modal_closed_by_cross(self, pages):
        pages.constructor.open(URL_MAIN)
        pages.header.wait_main_page_ready()
        pages.constructor.open_first_ingredient_card()
        pages.constructor.wait_ingredient_modal_visible()
        pages.constructor.close_ingredient_modal()
        pages.constructor.wait_ingredient_modal_closed()
        assert pages.constructor.ingredient_modal_heading_not_displayed()

    @allure.title("При добавлении начинки увеличивается её счётчик")
    def test_filling_counter_increases_when_added(self, pages):
        pages.constructor.open(URL_MAIN)
        pages.header.wait_main_page_ready()
        before, after = pages.constructor.drag_first_filling_and_read_counter()
        assert after > before

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_logged_user_can_place_order(self, pages, registered_user):
        pages.login.open(URL_LOGIN)
        pages.login.login(registered_user["email"], registered_user["password"])
        pages.login.wait_authenticated()
        pages.login.open(URL_MAIN)
        pages.header.wait_main_page_ready()
        pages.header.go_to_constructor()
        pages.constructor.build_minimal_burger_for_order()
        pages.constructor.click_place_order()
        number = pages.constructor.wait_order_number_from_modal()
        assert len(number) >= 4
