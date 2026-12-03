from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import ConstructorPageLocators

def test_constructor_switch_tabs(driver):
    # Ждем, пока загрузится главная страница (появится заголовок «Булки»)
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(ConstructorPageLocators.BUNS_HEADER)
    )
    
    # 1. Кликаем на вкладку «Соусы»
    driver.find_element(*ConstructorPageLocators.SAUCES_TAB).click()
    # Ждем появления заголовка «Соусы»
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(ConstructorPageLocators.SAUCES_HEADER)
    )
    # Проверяем, что заголовок отображается
    assert driver.find_element(*ConstructorPageLocators.SAUCES_HEADER).is_displayed()
    
    # 2. Кликаем на вкладку «Начинки»
    driver.find_element(*ConstructorPageLocators.FILLINGS_TAB).click()
    # Ждем появления заголовка «Начинки»
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(ConstructorPageLocators.FILLINGS_HEADER)
    )
    assert driver.find_element(*ConstructorPageLocators.FILLINGS_HEADER).is_displayed()
    
    # 3. Кликаем на вкладку «Булки»
    driver.find_element(*ConstructorPageLocators.BUNS_TAB).click()
    # Ждем появления заголовка «Булки»
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(ConstructorPageLocators.BUNS_HEADER)
    )
    assert driver.find_element(*ConstructorPageLocators.BUNS_HEADER).is_displayed()
    
    