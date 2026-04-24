import allure
from selenium.webdriver.support import expected_conditions as EC

from locators.locators import ForgotPasswordPageLocators
from pages.base_page import BasePage


class ForgotPasswordPage(BasePage):
    def __init__(self, driver, timeout=45):
        super().__init__(driver, timeout)
    @allure.step('Ввести email для восстановления доступа')
    def enter_reset_email(self, email: str) -> None:
        self.send_keys(ForgotPasswordPageLocators.INPUT_EMAIL, email)

    @allure.step('Нажать кнопку «Восстановить»')
    def click_restore_submit(self) -> None:
        loc = ForgotPasswordPageLocators.BUTTON_RESTORE
        self.wait.until(EC.element_to_be_clickable(loc))
        btn = self.driver.find_element(*loc)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
        try:
            btn.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", btn)

    @allure.step('Отправить форму восстановления пароля (email + «Восстановить»)')
    def request_reset(self, email: str) -> None:
        self.enter_reset_email(email)
        self.click_restore_submit()
