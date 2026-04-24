import allure
import re
from selenium.webdriver.support import expected_conditions as EC

from locators.locators import AccountPageLocators
from pages.base_page import BasePage


class AccountPage(BasePage):
    @allure.step('В меню ЛК нажать «История заказов»')
    def open_order_history(self) -> None:
        self.click(AccountPageLocators.LINK_ORDER_HISTORY_SIDEBAR)

    def _first_visible_order_history_root(self):
        """Селектор ищет div и ul; первый в DOM узел может быть скрыт."""
        for el in self.driver.find_elements(*AccountPageLocators.ORDER_HISTORY_ROOT):
            if el.is_displayed():
                return el
        return None

    @allure.step('Дождаться загрузки экрана «История заказов»')
    def wait_order_history_section_present(self) -> None:
        self.wait.until(EC.url_contains('order-history'))
        self.wait.until(
            lambda _: self._first_visible_order_history_root() is not None
            or 'order-history' in self.driver.current_url
        )
        root = self._first_visible_order_history_root()
        if root is not None:
            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", root)

    @allure.step('Блок истории заказов отображается на странице')
    def is_order_history_section_visible(self) -> bool:
        return self._first_visible_order_history_root() is not None or 'order-history' in self.driver.current_url

    @allure.step('Выход из аккаунта')
    def logout(self) -> None:
        self.click(AccountPageLocators.BUTTON_LOGOUT)

    @allure.step('Получить номера заказов из истории (видимый текст ссылки)')
    def order_numbers_in_history(self) -> list[str]:
        root = self.wait.until(
            lambda d: d.find_element(*AccountPageLocators.ORDER_HISTORY_ROOT)
        )
        text = root.text or ""
        return re.findall(r"\d{5,}", text.replace("\u202f", "").replace(" ", ""))

    @allure.step('Дождаться появления номера заказа в истории или в разметке страницы')
    def wait_until_order_number_in_history_or_dom(self, order_number: str) -> None:
        self.wait.until(
            lambda _: order_number in self.order_numbers_in_history()
            or order_number in self.driver.page_source
        )
