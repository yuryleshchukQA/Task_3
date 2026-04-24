import allure

from data import URL_FORGOT_PASSWORD, URL_LOGIN, URL_RESET_PASSWORD


@allure.suite("Восстановление пароля")
class TestPasswordRecovery:
    @allure.title("Переход по «Восстановить пароль» со страницы входа")
    def test_restore_password_link_from_login_page(self, driver, pages):
        pages.login.open(URL_LOGIN)
        pages.login.open_forgot_password()
        assert URL_FORGOT_PASSWORD.split("/")[-1] in driver.current_url

    @allure.title("Ввод email и отправка формы ведёт на страницу смены пароля")
    def test_forgot_password_submit_navigates_to_reset_page(self, driver, pages, registered_user):
        pages.forgot.open(URL_FORGOT_PASSWORD)
        pages.forgot.enter_reset_email(registered_user["email"])
        pages.forgot.click_restore_submit()
        reset_password_segment = URL_RESET_PASSWORD.rstrip("/").split("/")[-1]
        pages.forgot.wait_url_contains(reset_password_segment)
        assert reset_password_segment in driver.current_url

    @allure.title("Клик показать/скрыть пароль подсвечивает поле пароля")
    def test_toggle_password_visibility_marks_field_active(self, driver, pages, registered_user):
        pages.forgot.open(URL_FORGOT_PASSWORD)
        pages.forgot.request_reset(registered_user["email"])
        pages.forgot.wait_url_contains(URL_RESET_PASSWORD.split("/")[-1])
        pages.reset.enter_new_password("TempPass123!")
        pages.reset.toggle_password_visibility()
        assert pages.reset.password_field_is_active()
