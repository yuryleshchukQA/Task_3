import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from locators.locators import ConstructorLocators
from pages.base_page import BasePage


class ConstructorPage(BasePage):
    def _scroll_into_view_center(self, element) -> None:
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center', inline:'nearest'});",
            element,
        )

    def _basket_drop_element(self):
        el = self.wait.until(EC.presence_of_element_located(ConstructorLocators.BASKET_DROP_ZONE))
        self._scroll_into_view_center(el)
        return el

    def _first_visible_ingredient_link(self):
        links = self.wait.until(EC.presence_of_all_elements_located(ConstructorLocators.INGREDIENT_LINKS))
        if not links:
            raise RuntimeError("На вкладке нет карточек ингредиентов")
        return links[0]

    def _drag_to_basket(self, source) -> None:
        drop = self._basket_drop_element()
        self._scroll_into_view_center(source)
        self._scroll_into_view_center(drop)
        self.driver.execute_script(
            """
            const source = arguments[0];
            const target = arguments[1];
            const dataTransfer = new DataTransfer();
            source.dispatchEvent(new DragEvent('dragstart', {dataTransfer, bubbles: true}));
            target.dispatchEvent(new DragEvent('dragenter', {dataTransfer, bubbles: true}));
            target.dispatchEvent(new DragEvent('dragover', {dataTransfer, bubbles: true}));
            target.dispatchEvent(new DragEvent('drop', {dataTransfer, bubbles: true}));
            source.dispatchEvent(new DragEvent('dragend', {dataTransfer, bubbles: true}));
            """,
            source,
            drop,
        )

    @allure.step('Выбрать вкладку «Булки»')
    def open_buns_tab(self) -> None:
        self.click(ConstructorLocators.TAB_BUNS)

    @allure.step('Выбрать вкладку «Начинки»')
    def open_fillings_tab(self) -> None:
        self.click(ConstructorLocators.TAB_FILLINGS)

    @allure.step('Перетащить ингредиент в конструктор заказа')
    def drag_first_ingredient_to_basket(self) -> None:
        self.open_buns_tab()
        source = self._first_visible_ingredient_link()
        self._drag_to_basket(source)

    @allure.step('Добавить минимальный набор для заказа: булка и начинка')
    def build_minimal_burger_for_order(self) -> None:
        self.open_buns_tab()
        bun = self._first_visible_ingredient_link()
        self._drag_to_basket(bun)
        self.open_fillings_tab()
        filling = self._first_visible_ingredient_link()
        self._drag_to_basket(filling)

    @allure.step('Открыть карточку первого ингредиента на вкладке «Булки»')
    def open_first_ingredient_card(self) -> None:
        self.open_buns_tab()
        links = self.driver.find_elements(*ConstructorLocators.INGREDIENT_LINKS)
        links[0].click()

    @allure.step('Дождаться заголовка модального окна ингредиента')
    def wait_ingredient_modal_visible(self) -> None:
        self.wait.until(EC.visibility_of_element_located(ConstructorLocators.MODAL_INGREDIENT_TITLE))

    @allure.step('Текст заголовка модалки «Детали ингредиента»')
    def ingredient_modal_heading_text(self) -> str:
        return self.text(ConstructorLocators.MODAL_INGREDIENT_TITLE)

    @allure.step('Дождаться закрытия модального окна ингредиента')
    def wait_ingredient_modal_closed(self) -> None:
        self.wait.until(EC.invisibility_of_element_located(ConstructorLocators.MODAL_INGREDIENT_TITLE))

    @allure.step('Заголовок модалки ингредиента отсутствует или скрыт')
    def ingredient_modal_heading_not_displayed(self) -> bool:
        els = self.driver.find_elements(*ConstructorLocators.MODAL_INGREDIENT_TITLE)
        return len(els) == 0 or all(not el.is_displayed() for el in els)

    @allure.step('Закрыть модальное окно ингредиента')
    def close_ingredient_modal(self) -> None:
        self.click(ConstructorLocators.MODAL_INGREDIENT_CLOSE_BUTTON)

    @allure.step('Оформить заказ')
    def click_place_order(self) -> None:
        self.click(ConstructorLocators.BUTTON_PLACE_ORDER)

    @allure.step('Получить счётчик для первого ингредиента на вкладке «Начинки»')
    def counter_value_first_filling(self) -> int:
        self.open_fillings_tab()
        card = self.driver.find_elements(*ConstructorLocators.INGREDIENT_LINKS)[0]
        try:
            num_el = card.find_element(By.CSS_SELECTOR, "[class*='counter']")
            raw = num_el.text.strip()
        except Exception:
            raw = card.find_element(By.XPATH, ".//*[contains(@class,'digits')]").text.strip()
        return int(raw) if raw else 0

    @allure.step('Добавить первую начинку в заказ и вернуть новое значение счётчика')
    def drag_first_filling_and_read_counter(self) -> tuple[int, int]:
        self.open_fillings_tab()
        before = self.counter_value_first_filling()
        filling = self._first_visible_ingredient_link()
        self._drag_to_basket(filling)
        after = self.counter_value_first_filling()
        return before, after

    @allure.step('Дождаться номера заказа в модальном окне')
    def wait_order_number_from_modal(self) -> str:
        self.wait.until(EC.visibility_of_element_located(ConstructorLocators.ORDER_NUMBER_IN_MODAL))

        def order_digits_ready(_):
            raw = self.driver.find_element(*ConstructorLocators.ORDER_NUMBER_IN_MODAL).text
            digits = "".join(ch for ch in raw if ch.isdigit())
            return len(digits) >= 4 and digits != "9999"

        self.wait.until(order_digits_ready)
        raw = self.text(ConstructorLocators.ORDER_NUMBER_IN_MODAL)
        return "".join(ch for ch in raw if ch.isdigit())
