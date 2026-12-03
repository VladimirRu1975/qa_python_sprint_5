from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators

# Тест 1: Проверка входа через кнопку на главной
def test_login_via_main_page_button(driver):
    # Кликаем по кнопке на главной
    driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
    
    # Ждем форму входа
    WebDriverWait(driver, 3).until(
        EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
    )
    
    # Вводим данные
    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys("vladimirrublev_59123@yandex.ru")
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("Vladimir_qa_59")
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
    
    # Проверяем, что вошли
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(MainPageLocators.MAKE_ORDER_BUTTON)
    )
    assert driver.find_element(*MainPageLocators.MAKE_ORDER_BUTTON).is_displayed()

# Тест 2: Проверка входа через кнопку «Личный кабинет»
def test_login_via_personal_account_button(driver):
    driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
    
    WebDriverWait(driver, 3).until(
        EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
    )
    
    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys("vladimirrublev_59123@yandex.ru")
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("Vladimir_qa_59")
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
    
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(MainPageLocators.MAKE_ORDER_BUTTON)
    )
    assert driver.find_element(*MainPageLocators.MAKE_ORDER_BUTTON).is_displayed()
 
# Тест 3: Проверка, что после авторизации открывается личный кабинет
def test_go_to_personal_account_after_login(authorized_driver):
    # Тест получает УЖЕ авторизованный браузер. 
    # Нам больше не нужно писать ввод логина и пароля!
    authorized_driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
    
    # Проверяем, что перешли в ЛК (например, появилась кнопка «Выйти»)
    # Локатор для кнопки «Выйти» мы добавим позже, пока просто ждем текст
    WebDriverWait(authorized_driver, 3).until(
    EC.visibility_of_element_located((By.XPATH, "//button[contains(text(), 'Выход')]"))
    )
    
    