from selenium.webdriver.common.by import By

def test_open_main_page(driver):
    # Проверяем, что заголовок страницы содержит название бургерной
    assert "Stellar Burgers" in driver.title