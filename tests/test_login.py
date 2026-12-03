from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators

def test_login_via_main_page_button(driver):
    # 1. Клик по «Войти в аккаунт»
    driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
    
    # 2. Ждём форму входа
    WebDriverWait(driver, 3).until(
        EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
    )
    
    # 3. Вводим данные (вставь свои логин и пароль!)
    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys("vladimirrublev_59123@yandex.ru")
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("Vladimir_qa_59")
    
    # 4. Клик по «Войти»
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
    
    # 5. Ждём загрузки главной (появления кнопки «Оформить заказ»)
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(MainPageLocators.MAKE_ORDER_BUTTON)
    )
    
    # 6. Проверяем, что кнопка отображается
    assert driver.find_element(*MainPageLocators.MAKE_ORDER_BUTTON).is_displayed()