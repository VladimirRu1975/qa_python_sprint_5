from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, ConstructorPageLocators, ProfilePageLocators

class TestNavigation:
    def test_go_to_constructor_from_profile(self, authorized_driver):
        # 1. Переходим в личный кабинет
        authorized_driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        # 2. Ждем, пока загрузится ЛК (появится кнопка Выход)
        WebDriverWait(authorized_driver, 5).until(EC.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON))
        
        # 3. Кликаем на Конструктор
        authorized_driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON).click()
        # 4. Ждем загрузки Конструктора и проверяем
        WebDriverWait(authorized_driver, 5).until(EC.visibility_of_element_located(ConstructorPageLocators.BUNS_TAB))
        assert authorized_driver.find_element(*ConstructorPageLocators.BUNS_TAB).is_displayed()

    def test_go_to_constructor_via_logo(self, authorized_driver):
        # 1. Переходим в личный кабинет
        authorized_driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        # 2. Ждем загрузки ЛК
        WebDriverWait(authorized_driver, 5).until(EC.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON))
        
        # 3. Кликаем на логотип
        authorized_driver.find_element(*MainPageLocators.LOGO).click()
        # 4. Ждем загрузки Конструктора и проверяем
        WebDriverWait(authorized_driver, 5).until(EC.visibility_of_element_located(ConstructorPageLocators.BUNS_TAB))
        assert authorized_driver.find_element(*ConstructorPageLocators.BUNS_TAB).is_displayed()
        
        