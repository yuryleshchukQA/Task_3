import allure
from selenium.webdriver.support import expected_conditions as EC

from data import URL_LOGIN, URL_MAIN


@allure.suite("Личный кабинет")
class TestPersonalAccount:
    @allure.title("Переход в личный кабинет после авторизации")
    def test_navigate_to_personal_account(self, driver, pages, registered_user):
        pages.login.open(URL_LOGIN)
        pages.login.login(registered_user["email"], registered_user["password"])
        pages.login.wait_authenticated()
        pages.login.open(URL_MAIN)
        pages.header.go_to_account()
        assert "/account" in driver.current_url

    @allure.title("Переход в раздел «История заказов»")
    def test_open_order_history_section(self, driver, pages, registered_user):
        pages.login.open(URL_LOGIN)
        pages.login.login(registered_user["email"], registered_user["password"])
        pages.login.wait_authenticated()
        pages.login.open(URL_MAIN)
        pages.header.go_to_account()
        pages.account.open_order_history()
        pages.account.wait.until(EC.url_contains("order-history"))
        assert "/account/order-history" in driver.current_url
        pages.account.wait_order_history_section_present()
        assert pages.account.is_order_history_section_visible()

    @allure.title("Выход из аккаунта")
    def test_logout(self, driver, pages, registered_user):
        pages.login.open(URL_LOGIN)
        pages.login.login(registered_user["email"], registered_user["password"])
        pages.login.wait_authenticated()
        pages.login.open(URL_MAIN)
        pages.header.go_to_account()
        pages.account.logout()
        pages.login.wait.until(EC.url_contains("/login"))
        assert "/login" in driver.current_url
