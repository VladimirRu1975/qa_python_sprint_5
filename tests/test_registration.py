import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators
from helpers import generate_email, generate_password

class TestRegistration:
    def test_successful_registration(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(RegisterPageLocators.REGISTER_BUTTON))
        
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys("Тестовый Пользователь")
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(generate_password())
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        assert driver.find_element(*LoginPageLocators.LOGIN_BUTTON).is_displayed()

    def test_registration_with_short_password_error(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(RegisterPageLocators.REGISTER_BUTTON))
        
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys("Тест")
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys("12345") # Короткий пароль
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
        
        error = WebDriverWait(driver, 3).until(EC.visibility_of_element_located(RegisterPageLocators.PASSWORD_ERROR))
        assert error.text == "Некорректный пароль"
    
    