import allure
from selenium.webdriver.support import expected_conditions as EC

from locators.locators import ConstructorLocators, HeaderLocators
from pages.base_page import BasePage


class HeaderPage(BasePage):
    @allure.step('Дождаться загрузки главной (ингредиенты и шапка)')
    def wait_main_page_ready(self) -> None:
        self.wait.until(EC.presence_of_element_located(ConstructorLocators.INGREDIENT_LINKS))
        self.wait.until(EC.visibility_of_element_located(HeaderLocators.LINK_FEED))

    @allure.step('Перейти в раздел «Конструктор» из шапки')
    def go_to_constructor(self) -> None:
        self.click(HeaderLocators.LINK_CONSTRUCTOR)

    @allure.step('Перейти в раздел «Лента заказов» из шапки')
    def go_to_feed(self) -> None:
        self.click(HeaderLocators.LINK_FEED)

    @allure.step('Перейти в «Личный кабинет» из шапки')
    def go_to_account(self) -> None:
        self.click(HeaderLocators.LINK_ACCOUNT)
