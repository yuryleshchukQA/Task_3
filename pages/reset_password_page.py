import allure

from locators.locators import ResetPasswordPageLocators
from pages.base_page import BasePage


class ResetPasswordPage(BasePage):
    def __init__(self, driver, timeout=45):
        super().__init__(driver, timeout)

    @allure.step('Ввести новый пароль в поле')
    def enter_new_password(self, password: str) -> None:
        self.send_keys(ResetPasswordPageLocators.PASSWORD_FIELD, password)

    @allure.step('Клик по иконке показать/скрыть пароль')
    def toggle_password_visibility(self) -> None:
        self.click(ResetPasswordPageLocators.SHOW_HIDE_PASSWORD_ICON)

    @allure.step('Пароль показан как текст (type=text после «глаза»)')
    def password_field_is_active(self) -> bool:
        loc = ResetPasswordPageLocators.PASSWORD_FIELD
        self.wait.until(lambda _: self.driver.find_element(*loc).get_attribute("type") == "text")
        return True
