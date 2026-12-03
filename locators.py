from selenium.webdriver.common.by import By

class MainPageLocators:
    # Кнопка «Войти в аккаунт» на главной странице
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")
    # Кнопка «Личный Кабинет» в шапке сайта
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    # Кнопка «Оформить заказ» (появляется после входа)
    MAKE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    # Кнопка «Выход» в личном кабинете
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")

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
    
class RegisterPageLocators:
    # Поле ввода «Имя»
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    
    # Поле ввода «Email»
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    
    # Поле ввода «Пароль» (у него name="Пароль")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    # или можно оставить (By.NAME, "Пароль") - это тоже сработает
    
    # Кнопка «Зарегистрироваться»
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
    
    # Ошибка «Некорректный пароль»
    PASSWORD_ERROR = (By.XPATH, "//p[text()='Некорректный пароль']")
    
class ConstructorPageLocators:
    # Вкладки
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']")
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")
    
    # Заголовки разделов (чтобы проверить, что скролл сработал)
    BUNS_HEADER = (By.XPATH, "//h2[text()='Булки']")
    SAUCES_HEADER = (By.XPATH, "//h2[text()='Соусы']")
    FILLINGS_HEADER = (By.XPATH, "//h2[text()='Начинки']")
    
    