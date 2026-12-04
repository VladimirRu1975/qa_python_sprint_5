from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators, ProfilePageLocators

class TestLogin:
    def test_login_via_main_page(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys("vladimirrublev_59123@yandex.ru")
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("Vladimir_qa_59")
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.MAKE_ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.MAKE_ORDER_BUTTON).is_displayed()

    def test_login_via_personal_account_btn(self, driver):
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys("vladimirrublev_59123@yandex.ru")
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("Vladimir_qa_59")
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.MAKE_ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.MAKE_ORDER_BUTTON).is_displayed()

    def test_login_via_register_form(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(LoginPageLocators.ENTER_LINK))
        driver.find_element(*LoginPageLocators.ENTER_LINK).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys("vladimirrublev_59123@yandex.ru")
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("Vladimir_qa_59")
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.MAKE_ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.MAKE_ORDER_BUTTON).is_displayed()

    def test_login_via_forgot_password_form(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        driver.find_element(*LoginPageLocators.FORGOT_PASSWORD_LINK).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(LoginPageLocators.ENTER_LINK))
        driver.find_element(*LoginPageLocators.ENTER_LINK).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys("vladimirrublev_59123@yandex.ru")
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("Vladimir_qa_59")
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.MAKE_ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.MAKE_ORDER_BUTTON).is_displayed()

    def test_go_to_personal_account_after_login(self, authorized_driver):
        authorized_driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(authorized_driver, 3).until(EC.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON))
        assert authorized_driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).is_displayed()
    
    