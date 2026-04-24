import re

import allure
from selenium.webdriver.support import expected_conditions as EC

from locators.locators import FeedPageLocators
from pages.base_page import BasePage


class FeedPage(BasePage):
    def __init__(self, driver, timeout=90):
        super().__init__(driver, timeout)

    @allure.step('Дождаться загрузки ленты заказов')
    def wait_feed_loaded(self) -> None:
        self.wait.until(EC.visibility_of_element_located(FeedPageLocators.PAGE_TITLE))
        self.wait.until(EC.visibility_of_element_located(FeedPageLocators.VALUE_DONE_TOTAL))

    @allure.step('Получить значение «Выполнено за всё время»')
    def get_done_total_count(self) -> int:
        raw = self.wait_until_text_not_empty(FeedPageLocators.VALUE_DONE_TOTAL)
        return int(re.sub(r"\D", "", raw))

    @allure.step('Получить значение «Выполнено за сегодня»')
    def get_done_today_count(self) -> int:
        raw = self.wait_until_text_not_empty(FeedPageLocators.VALUE_DONE_TODAY)
        return int(re.sub(r"\D", "", raw))

    @allure.step('Открыть первый заказ в ленте')
    def open_first_feed_order_card(self) -> None:
        self.wait.until(EC.presence_of_all_elements_located(FeedPageLocators.ORDER_CARDS))
        cards = self.driver.find_elements(*FeedPageLocators.ORDER_CARDS)
        cards[0].click()

    @allure.step('Проверить: открыто модальное окно с номером заказа')
    def order_modal_displays_number(self) -> str:
        self.wait.until(EC.visibility_of_element_located(FeedPageLocators.ORDER_DETAILS_NUMBER))
        raw = self.text(FeedPageLocators.ORDER_DETAILS_NUMBER)
        return "".join(ch for ch in raw if ch.isdigit())

    @allure.step('Номера заказов в блоке «В работе»')
    def numbers_in_progress_section(self) -> list[str]:
        els = self.driver.find_elements(*FeedPageLocators.SECTION_IN_PROGRESS_NUMBERS)
        result = []
        for el in els:
            digits = "".join(ch for ch in el.text if ch.isdigit())
            if digits:
                result.append(digits)
        return result

    @allure.step('Номера заказов в колонках статусов (готовятся / в работе)')
    def order_numbers_in_status_columns(self) -> list[str]:
        loc = FeedPageLocators.ORDER_STATUS_COLUMN_NUMBERS
        result = []
        for el in self.driver.find_elements(*loc):
            digits = "".join(ch for ch in el.text if ch.isdigit())
            if digits:
                result.append(digits)
        return result

    @allure.step('Проверить: номер заказа присутствует в карточках ленты')
    def feed_contains_order_number(self, order_number: str) -> bool:
        self.wait.until(EC.presence_of_all_elements_located(FeedPageLocators.ORDER_CARDS))
        for a in self.driver.find_elements(*FeedPageLocators.ORDER_CARDS):
            if order_number in a.text.replace(" ", ""):
                return True
        return False

    @allure.step('Дождаться появления номера заказа среди карточек ленты')
    def wait_until_feed_contains_order_number(self, order_number: str) -> None:
        self.wait.until(lambda _: self.feed_contains_order_number(order_number))

    @allure.step('Дождаться роста счётчика «Выполнено за всё время»')
    def wait_until_done_total_exceeds(self, previous: int) -> None:
        self.wait.until(lambda _: self.get_done_total_count() > previous)

    @allure.step('Дождаться роста счётчика «Выполнено за сегодня»')
    def wait_until_done_today_exceeds(self, previous: int) -> None:
        self.wait.until(lambda _: self.get_done_today_count() > previous)

    @allure.step('Дождаться появления номера в колонках статусов или в разметке ленты')
    def wait_until_order_in_progress_or_feed_dom(self, order_number: str) -> None:
        self.wait.until(
            lambda _: order_number in self.order_numbers_in_status_columns()
            or order_number in self.driver.page_source
        )
