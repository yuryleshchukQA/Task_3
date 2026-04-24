import allure

from data import URL_FEED, URL_LOGIN, URL_MAIN


@allure.suite("Лента заказов")
class TestFeed:
    @allure.title("Клик по заказу открывает окно с деталями заказа")
    def test_feed_order_click_opens_detail_modal(self, driver, pages):
        pages.feed.open(URL_FEED)
        pages.feed.wait_feed_loaded()
        pages.feed.open_first_feed_order_card()
        number = pages.feed.order_modal_displays_number()
        assert len(number) >= 4

    @allure.title("Заказ пользователя из «История заказов» виден в «Ленте заказов»")
    def test_history_order_visible_in_public_feed(
        self,
        driver,
        pages,
        registered_user,
    ):
        pages.login.open(URL_LOGIN)
        pages.login.login(registered_user["email"], registered_user["password"])
        pages.login.wait_authenticated()
        pages.login.open(URL_MAIN)
        pages.header.go_to_constructor()
        pages.constructor.build_minimal_burger_for_order()
        pages.constructor.click_place_order()
        order_number = pages.constructor.wait_order_number_from_modal()

        pages.login.open(URL_MAIN)
        pages.header.go_to_account()
        pages.account.open_order_history()
        pages.account.wait_until_order_number_in_history_or_dom(order_number)

        pages.header.go_to_feed()
        pages.feed.wait_feed_loaded()
        driver.refresh()
        pages.feed.wait_feed_loaded()
        pages.feed.wait_until_feed_contains_order_number(order_number)
        assert pages.feed.feed_contains_order_number(order_number)

    @allure.title("После нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_done_counter_increases(self, driver, pages, registered_user):
        pages.feed.open(URL_FEED)
        pages.feed.wait_feed_loaded()
        total_before = pages.feed.get_done_total_count()

        pages.login.open(URL_LOGIN)
        pages.login.login(registered_user["email"], registered_user["password"])
        pages.login.wait_authenticated()
        pages.login.open(URL_MAIN)
        pages.header.go_to_constructor()
        pages.constructor.build_minimal_burger_for_order()
        pages.constructor.click_place_order()
        pages.constructor.wait_order_number_from_modal()

        pages.header.go_to_feed()
        pages.feed.wait_feed_loaded()
        pages.feed.wait_until_done_total_exceeds(total_before)
        assert pages.feed.get_done_total_count() > total_before

    @allure.title("После нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_today_done_counter_increases(self, driver, pages, registered_user):
        pages.feed.open(URL_FEED)
        pages.feed.wait_feed_loaded()
        today_before = pages.feed.get_done_today_count()

        pages.login.open(URL_LOGIN)
        pages.login.login(registered_user["email"], registered_user["password"])
        pages.login.wait_authenticated()
        pages.login.open(URL_MAIN)
        pages.header.go_to_constructor()
        pages.constructor.build_minimal_burger_for_order()
        pages.constructor.click_place_order()
        pages.constructor.wait_order_number_from_modal()

        pages.header.go_to_feed()
        pages.feed.wait_feed_loaded()
        pages.feed.wait_until_done_today_exceeds(today_before)
        assert pages.feed.get_done_today_count() > today_before

    @allure.title("После оформления заказа номер попадает в блок «В работе»")
    def test_new_order_number_appears_in_progress_section(self, driver, pages, registered_user):
        pages.login.open(URL_LOGIN)
        pages.login.login(registered_user["email"], registered_user["password"])
        pages.login.wait_authenticated()
        pages.login.open(URL_MAIN)
        pages.header.go_to_constructor()
        pages.constructor.build_minimal_burger_for_order()
        pages.constructor.click_place_order()
        order_number = pages.constructor.wait_order_number_from_modal()

        pages.header.go_to_feed()
        pages.feed.wait_feed_loaded()
        pages.feed.wait_until_order_in_progress_or_feed_dom(order_number)
        nums = pages.feed.order_numbers_in_status_columns()
        assert order_number in nums or order_number in driver.page_source
