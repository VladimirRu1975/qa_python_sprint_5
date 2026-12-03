from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators

def test_logout(authorized_driver):
    # 1. Кликаем по «Личный кабинет» (мы уже авторизованы)
    authorized_driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
    
    # 2. Ждем загрузки личного кабинета (появления кнопки «Выход»)
    logout_btn = WebDriverWait(authorized_driver, 5).until(
        EC.visibility_of_element_located(MainPageLocators.LOGOUT_BUTTON)
    )
    
    # 3. Кликаем по кнопке «Выход»
    logout_btn.click()
    
     # 4. Ждем, пока нас перекинет на страницу входа 
    # (там есть кнопка «Войти»)
    WebDriverWait(authorized_driver, 5).until(
        EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
    )
    
    # 5. Проверяем, что мы действительно вышли и видим форму входа
    assert authorized_driver.find_element(*LoginPageLocators.LOGIN_BUTTON).is_displayed()
    
    