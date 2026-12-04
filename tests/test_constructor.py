import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import ConstructorPageLocators

class TestConstructor:
    @pytest.mark.parametrize("tab_locator, header_locator", [
        (ConstructorPageLocators.SAUCES_TAB, ConstructorPageLocators.SAUCES_HEADER),
        (ConstructorPageLocators.FILLINGS_TAB, ConstructorPageLocators.FILLINGS_HEADER),
        (ConstructorPageLocators.BUNS_TAB, ConstructorPageLocators.BUNS_HEADER)
    ])
    def test_switch_tabs(self, driver, tab_locator, header_locator):
        # Ждем загрузки страницы
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(ConstructorPageLocators.BUNS_TAB)
        )
        
        # Кликаем по вкладке (через JS, чтобы обойти перекрытие)
        tab = driver.find_element(*tab_locator)
        driver.execute_script("arguments[0].click();", tab)
        
        # Ждем, пока появится нужный заголовок раздела
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(header_locator)
        )
        
        # Проверяем, что заголовок отображается
        assert driver.find_element(*header_locator).is_displayed()
    
    