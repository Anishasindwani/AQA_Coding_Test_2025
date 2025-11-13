import pytest
import time
from utilities.readProperties import ReadConfig
from selenium.webdriver.common.by import By
from pageobject.saucedemo import SauceDemoPage

class Test_001_FailedLogin:
    baseURL = ReadConfig.getApplicationURL()

    @pytest.mark.failed
    def test_failed_login(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.saucedemo = SauceDemoPage(self.driver)
        self.saucedemo.enter_username("locked_out_user")
        self.saucedemo.enter_password("secret_sauce")
        self.saucedemo.click_login()
        time.sleep(2)

        success_msg = self.driver.find_element(by=By.XPATH, value="//*[@id='login_button_container']/div/form/div[3]/h3").text
        print(success_msg)

        if "Epic sadface: Sorry, this user has been locked out" in success_msg:
            assert True
        else:
            self.driver.save_screenshot("/home/anishasindwani/PycharmProjectsunifyng/PythonProject2/screenshots/saucedemo/" + "customerwithoutrecipe.png")
            assert False

        self.driver.close()