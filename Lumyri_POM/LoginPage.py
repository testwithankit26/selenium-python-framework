from selenium.webdriver.common.by import By

import Constant


class LoginPage:
    def __init__(self, driver):

        self.username_field = driver.find_element(By.XPATH, "//input[@placeholder='Email Address']")
        self.password_field = driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        self.Remember_checkbox = driver.find_element(By.XPATH, "//label[@for='rememberMe']")
        self.login_button = driver.find_element(By.XPATH,  "//button[@type='submit']")

    def enter_username(self, username):
        self.username_field.send_keys(Constant.User_Emailid)

    def enter_password(self, password):
        self.password_field.send_keys(Constant.User_Password)

    def click_Remember_checkbox(self):
        self.Remember_checkbox.click()

    def click_login_button(self):
        self.login_button.click()

