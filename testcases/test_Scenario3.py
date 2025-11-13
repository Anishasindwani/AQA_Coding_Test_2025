import pytest
import time
from utilities.readProperties import ReadConfig
from selenium.webdriver.common.by import By
from pageobject.saucedemo import SauceDemoPage
import csv

class Test_001_ExtractData:
    baseURL = ReadConfig.getApplicationURL()

    @pytest.mark.extract
    def test_extract_data(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.saucedemo = SauceDemoPage(self.driver)
        self.saucedemo.enter_username("standard_user")
        self.saucedemo.enter_password("secret_sauce")
        self.saucedemo.click_login()
        time.sleep(2)

        products = self.driver.find_elements(By.CLASS_NAME, "inventory_item")
        data = []
        for item in products:
            name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
            price = item.find_element(By.CLASS_NAME, "inventory_item_price").text
            print(f"🛒 {name} — {price}")
            data.append([name, price])

        with open("scenario3_product_data.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Product Name", "Price"])
            writer.writerows(data)

        print("✅ Product data saved to scenario3_product_data.csv")

        self.saucedemo.click_menu()
        self.saucedemo.click_logout()
        time.sleep(2)

        if "saucedemo.com" in self.driver.current_url:
            print("✅ Logged out successfully and returned to login page.")
        else:
            print("❌ Logout failed.")

        self.driver.close()