import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://stellarburgers.education-services.ru/")
    yield driver
    driver.quit()

# Новая фикстура: использует driver и сразу логинится
@pytest.fixture
def authorized_driver(driver):
    # 1. Кликаем по кнопке «Войти в аккаунт» на главной
    driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
    
    # 2. Ждем, пока загрузится форма (появится кнопка «Войти»)
    WebDriverWait(driver, 3).until(
        EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
    )
    
    # 3. Вводим данные (вставь свои реальные логин и пароль)
    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys("vladimirrublev_59123@yandex.ru")
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("Vladimir_qa_59")
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
    
    # 4. Ждем загрузки главной страницы (появления кнопки «Оформить заказ»)
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(MainPageLocators.MAKE_ORDER_BUTTON)
    )
    
    # Отдаем драйвер дальше в тест
    yield driver
    
    