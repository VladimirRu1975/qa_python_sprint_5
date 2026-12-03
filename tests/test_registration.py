import random
import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, RegisterPageLocators, LoginPageLocators

# Генератор email
def generate_email():
    return f"test_user_{random.randint(100, 999)}@yandex.ru"

# Тест1 Успешная регистрация
def test_successful_registration(driver):
    driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
    WebDriverWait(driver, 3).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
    driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
    
    WebDriverWait(driver, 3).until(EC.visibility_of_element_located(RegisterPageLocators.REGISTER_BUTTON))
    
    # Вводим данные
    driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys("Тестовый Пользователь")
    driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(generate_email())
    driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys("password123") # Пароль > 6 символов
    
    driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
    
    # После успешной регистрации нас должно перекинуть на страницу входа (или сразу в ЛК)
    # Ждем кнопку «Войти»
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
    )
    # Проверяем, что мы не на странице регистрации
    assert driver.find_element(*LoginPageLocators.LOGIN_BUTTON).is_displayed()
    
# Тест2 Ошибка при коротком пароле
def test_registration_with_short_password_error(driver):
    driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
    WebDriverWait(driver, 3).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
    driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
    
    WebDriverWait(driver, 3).until(EC.visibility_of_element_located(RegisterPageLocators.REGISTER_BUTTON))
    
    driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys("Тест")
    driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(generate_email())
    driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys("12345") # 5 символов (меньше 6)
    
    driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
    
    # Ждем появления текста ошибки
    error = WebDriverWait(driver, 3).until(
        EC.visibility_of_element_located(RegisterPageLocators.PASSWORD_ERROR)
    )
    assert error.text == "Некорректный пароль"
    
    