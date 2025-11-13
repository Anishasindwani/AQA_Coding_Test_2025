import pytest
import time
from utilities.readProperties import ReadConfig
from selenium.webdriver.common.by import By
from pageobject.saucedemo import SauceDemoPage

class Test_001_SuccessfulLogin:
    baseURL = ReadConfig.getApplicationURL()

    @pytest.mark.success
    def test_successful_login(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.saucedemo = SauceDemoPage(self.driver)
        self.saucedemo.enter_username("standard_user")
        self.saucedemo.enter_password("secret_sauce")
        self.saucedemo.click_login()
        time.sleep(2)

        try:
            logo = self.driver.find_element(By.CLASS_NAME, "app_logo")
            if logo.is_displayed():
                assert True
                print("✅ Login successful and app logo found.")
            else:
                assert False
                print("❌ Login successful but logo not found.")
        except Exception as e:
            print("❌ Login failed:", e)

        self.driver.close()