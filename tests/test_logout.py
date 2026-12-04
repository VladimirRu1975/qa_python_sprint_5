from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators, ProfilePageLocators

class TestLogout:
    def test_logout(self, authorized_driver):
        authorized_driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        logout_btn = WebDriverWait(authorized_driver, 5).until(
            EC.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON)
        )
        logout_btn.click()
        WebDriverWait(authorized_driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
        )
        assert authorized_driver.find_element(*LoginPageLocators.LOGIN_BUTTON).is_displayed()
    
    