from selenium.webdriver.common.by import By

class MainPageLocators:
    # Кнопка «Войти в аккаунт» на главной странице
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")
    # Кнопка «Личный Кабинет» в шапке сайта
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    # Кнопка «Оформить заказ» (появляется после входа)
    MAKE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

class LoginPageLocators:
    # Поле ввода Email
    EMAIL_INPUT = (By.NAME, "name")
    # Поле ввода Пароля
    PASSWORD_INPUT = (By.NAME, "Пароль")
    # Кнопка «Войти» на форме
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    # Ссылка «Зарегистрироваться»
    REGISTER_LINK = (By.XPATH, "//a[@href='/register']")
    # Ссылка «Восстановить пароль»
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[@href='/forgot-password']")
    
    