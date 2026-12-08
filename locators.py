from selenium.webdriver.common.by import By

class MainPageLocators:
    # Кнопка «Войти в аккаунт» на главной странице
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")
    # Кнопка «Личный Кабинет» в шапке сайта
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    # Кнопка «Оформить заказ» (появляется после успешного входа)
    MAKE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    # Кнопка «Конструктор» в шапке сайта
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    # Логотип Stellar Burgers в шапке сайта
    LOGO = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]/a")

class LoginPageLocators:
    # Поле ввода Email на странице входа
    EMAIL_INPUT = (By.NAME, "name")
    # Поле ввода Пароля на странице входа
    PASSWORD_INPUT = (By.NAME, "Пароль")
    # Кнопка «Войти» на странице входа
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    # Ссылка «Зарегистрироваться» на странице входа
    REGISTER_LINK = (By.XPATH, "//a[@href='/register']")
    # Ссылка «Восстановить пароль» на странице входа
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[@href='/forgot-password']")
    # Ссылка «Войти» на страницах восстановления пароля и регистрации
    ENTER_LINK = (By.XPATH, "//a[text()='Войти']")

class RegisterPageLocators:
    # Поле ввода «Имя» на странице регистрации
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    # Поле ввода «Email» на странице регистрации
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    # Поле ввода «Пароль» на странице регистрации
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    # Кнопка «Зарегистрироваться» на странице регистрации
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
    # Текст ошибки «Некорректный пароль» при коротком пароле
    PASSWORD_ERROR = (By.XPATH, "//p[text()='Некорректный пароль']")

class ProfilePageLocators:
    # Кнопка «Выход» в личном кабинете
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")

class ConstructorPageLocators:
    # Вкладка «Булки» в конструкторе
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']")
    # Вкладка «Соусы» в конструкторе
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")
    # Вкладка «Начинки» в конструкторе
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")
    
    # Заголовок раздела «Булки»
    BUNS_HEADER = (By.XPATH, "//h2[text()='Булки']")
    # Заголовок раздела «Соусы»
    SAUCES_HEADER = (By.XPATH, "//h2[text()='Соусы']")
    # Заголовок раздела «Начинки»
    FILLINGS_HEADER = (By.XPATH, "//h2[text()='Начинки']")
    
    