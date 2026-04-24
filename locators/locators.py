from selenium.webdriver.common.by import By


class HeaderLocators:
    LINK_FEED = (
        By.XPATH,
        "//a[contains(@class,'header__link') and contains(@href,'feed')]",
    )
    LINK_ACCOUNT = (
        By.XPATH,
        "//a[contains(@class,'header__link') and contains(@href,'account')]",
    )
    LINK_CONSTRUCTOR = (
        By.XPATH,
        "//a[contains(@class,'header__link')][.//p[normalize-space()='Конструктор']]",
    )


class LoginPageLocators:
    INPUT_EMAIL = (By.XPATH, "//label[contains(.,'Email')]/following-sibling::input")
    INPUT_PASSWORD = (By.XPATH, "//label[contains(.,'Пароль')]/following-sibling::input")
    BUTTON_LOGIN_SUBMIT = (
        By.XPATH,
        "//button[contains(@class,'button') and contains(.,'Войти')]",
    )
    LINK_REGISTER = (By.XPATH, "//a[contains(.,'Зарегистрироваться')]")
    LINK_RESTORE_PASSWORD = (By.XPATH, "//a[contains(.,'Восстановить пароль')]")


class ForgotPasswordPageLocators:
    INPUT_EMAIL = (By.CSS_SELECTOR, "[class*='login'] input:first-of-type")
    BUTTON_RESTORE = (
        By.XPATH,
        "//button[contains(@class,'button_button')][contains(normalize-space(),'Восстановить')]",
    )


class ResetPasswordPageLocators:
    PASSWORD_FIELD = (By.CSS_SELECTOR, "input.input__textfield[name='Введите новый пароль']")
    SHOW_HIDE_PASSWORD_ICON = (
        By.XPATH,
        "//input[@name='Введите новый пароль']"
        "/following-sibling::div[contains(@class,'input__icon') and contains(@class,'input__icon-action')]",
    )


class ConstructorLocators:
    TAB_BUNS = (By.XPATH, "//div[contains(@class,'tab')][.//span[text()='Булки']]")
    TAB_SAUCES = (By.XPATH, "//div[contains(@class,'tab')][.//span[text()='Соусы']]")
    TAB_FILLINGS = (By.XPATH, "//div[contains(@class,'tab')][.//span[text()='Начинки']]")

    INGREDIENT_LINKS = (By.CSS_SELECTOR, "a[href*='/ingredient/']")

    BASKET_DROP_ZONE = (
        By.XPATH,
        "//span[contains(@class,'basket__listContainer')]",
    )

    MODAL_INGREDIENT_TITLE = (
        By.XPATH,
        "//h2[contains(@class,'text_type_main-large') and contains(.,'Детали ингредиента')]",
    )

    MODAL_INGREDIENT_CLOSE_BUTTON = (
        By.XPATH,
        "(//section[contains(@class,'Modal')]//button)[1]",
    )

    BUTTON_PLACE_ORDER = (
        By.XPATH,
        "//button[contains(@class,'button_button') and contains(.,'Оформить заказ')]",
    )

    ORDER_NUMBER_IN_MODAL = (
        By.XPATH,
        "//*[contains(@class,'Modal')]//*[contains(@class,'digits-large') "
        "or contains(@class,'text_type_digits-large')]",
    )


class AccountPageLocators:
    BUTTON_LOGOUT = (By.XPATH, "//button[contains(.,'Выход')]")
    LINK_ORDER_HISTORY_SIDEBAR = (
        By.XPATH,
        "//a[contains(@href,'order-history')][contains(normalize-space(),'История заказов')]",
    )
    ORDER_HISTORY_ROOT = (
        By.CSS_SELECTOR,
        "div[class*='OrderHistory_orderHistory'], ul[class*='OrderHistory_list']",
    )


class FeedPageLocators:
    PAGE_TITLE = (By.XPATH, "//h1[contains(.,'Лента заказов')]")

    ORDER_CARDS = (By.CSS_SELECTOR, "a[href^='/feed/']")

    VALUE_DONE_TOTAL = (By.XPATH, "(//*[contains(@class,'OrderFeed_number')])[1]")
    VALUE_DONE_TODAY = (By.XPATH, "(//*[contains(@class,'OrderFeed_number')])[2]")

    SECTION_IN_PROGRESS_NUMBERS = (
        By.XPATH,
        "//ul[contains(@class,'orderListReady')]//li[contains(@class,'digits')]",
    )

    ORDER_STATUS_COLUMN_NUMBERS = (
        By.XPATH,
        "//div[contains(@class,'orderStatusBox')]//li[contains(@class,'digits')]",
    )

    ORDER_DETAILS_NUMBER = (
        By.XPATH,
        "//div[contains(@class,'orderBox') or contains(@class,'pageBox')]//p[contains(@class,'digits-default')]",
    )
