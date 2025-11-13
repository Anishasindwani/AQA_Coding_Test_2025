import time
from selenium.webdriver.common.by import By

class SauceDemoPage:
    username_input_id ="user-name"
    password_input_id = "password"
    login_button_id = "login-button"
    menu_xpath = "//*[@id='react-burger-menu-btn']"
    logout_xpath = "//*[@id='logout_sidebar_link']"

    def __init__(self, driver):
        self.driver = driver
        time.sleep(1)

    def enter_username(self, username):
        self.driver.find_element(By.ID, self.username_input_id).send_keys(username)
        time.sleep(2)

    def enter_password(self, password):
        self.driver.find_element(By.ID, self.password_input_id).send_keys(password)
        time.sleep(2)

    def click_login(self):
        self.driver.find_element(By.ID, self.login_button_id).click()
        time.sleep(2)

    def click_menu(self):
        self.driver.find_element(By.XPATH, self.menu_xpath).click()
        time.sleep(2)

    def click_logout(self):
        self.driver.find_element(By.XPATH, self.logout_xpath).click()
        time.sleep(2)