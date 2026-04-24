import pytest
from selenium import webdriver

from data import TEST_USER_PASSWORD
from methods.auth_api import AuthApi
from pages.account_page import AccountPage
from pages.constructor_page import ConstructorPage
from pages.feed_page import FeedPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.header_page import HeaderPage
from pages.login_page import LoginPage
from pages.reset_password_page import ResetPasswordPage


class Pages:
    def __init__(self, driver):
        self.driver = driver
        self.login = LoginPage(driver)
        self.header = HeaderPage(driver)
        self.constructor = ConstructorPage(driver)
        self.account = AccountPage(driver)
        self.feed = FeedPage(driver)
        self.forgot = ForgotPasswordPage(driver)
        self.reset = ResetPasswordPage(driver)


@pytest.fixture(scope="function", params=("chrome", "firefox"))
def driver(request):
    name = request.param
    if name == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-search-engine-choice-screen")
        drv = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        drv = webdriver.Firefox(options=options)
    drv.implicitly_wait(0)
    yield drv
    drv.quit()


@pytest.fixture
def registered_user():
    email = AuthApi.generate_unique_email()
    password = TEST_USER_PASSWORD
    data = AuthApi.register_user(email, password)
    token = data["accessToken"]
    payload = {"email": email, "password": password, "token": token}
    yield payload
    AuthApi.delete_user(token)


@pytest.fixture
def pages(driver):
    return Pages(driver)
