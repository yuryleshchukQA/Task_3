import allure

from locators.locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    @allure.step('Авторизация пользователя')
    def login(self, email: str, password: str) -> None:
        self.send_keys(LoginPageLocators.INPUT_EMAIL, email)
        self.send_keys(LoginPageLocators.INPUT_PASSWORD, password)
        self.click(LoginPageLocators.BUTTON_LOGIN_SUBMIT)

    @allure.step('Дождаться успешной авторизации (токен в sessionStorage/localStorage)')
    def wait_authenticated(self) -> None:
        self.wait.until(
            lambda d: bool(
                d.execute_script(
                    "return localStorage.getItem('accessToken') "
                    "|| sessionStorage.getItem('accessToken');"
                )
            )
        )

    @allure.step('Открыть экран восстановления пароля')
    def open_forgot_password(self) -> None:
        self.click(LoginPageLocators.LINK_RESTORE_PASSWORD)
