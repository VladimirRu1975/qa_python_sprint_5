from selenium.webdriver.common.by import By

class TestMainPage:
    def test_open_main_page(self, driver):
    # Проверяем, что заголовок страницы содержит название бургерной
        assert "Stellar Burgers" in driver.title