import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import ConstructorPageLocators

class TestConstructor:
    # 1. Параметризованный тест для Соусов и Начинок (без условий!)
    @pytest.mark.parametrize("tab_locator, header_locator", [
        (ConstructorPageLocators.SAUCES_TAB, ConstructorPageLocators.SAUCES_HEADER),
        (ConstructorPageLocators.FILLINGS_TAB, ConstructorPageLocators.FILLINGS_HEADER)
    ])
    def test_switch_tabs(self, driver, tab_locator, header_locator):
        # Ждем загрузки страницы
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(ConstructorPageLocators.BUNS_TAB)
        )
        
        # Кликаем по нужной вкладке
        driver.execute_script("arguments[0].click();", driver.find_element(*tab_locator))
        
        # Ждем появления заголовка раздела
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(header_locator)
        )
        
        assert driver.find_element(*header_locator).is_displayed()

    # 2. Отдельный тест для Булок (сначала уходим с них, потом возвращаемся)
    def test_switch_to_buns_tab(self, driver):
        # Ждем загрузки страницы
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(ConstructorPageLocators.BUNS_TAB)
        )
        
        # Сначала переключаемся на Соусы, чтобы уйти с Булок
        driver.execute_script("arguments[0].click();", driver.find_element(*ConstructorPageLocators.SAUCES_TAB))
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(ConstructorPageLocators.SAUCES_HEADER)
        )
        
        # Теперь кликаем на Булки
        driver.execute_script("arguments[0].click();", driver.find_element(*ConstructorPageLocators.BUNS_TAB))
        
        # Ждем появления заголовка Булок
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(ConstructorPageLocators.BUNS_HEADER)
        )
        
        assert driver.find_element(*ConstructorPageLocators.BUNS_HEADER).is_displayed()
    
    