import time
from telnetlib import EC

from selenium.webdriver.common.by import By
import re

from urllib3.util import wait

import Constant
from Base import Base


def test_login_valid():
        base = Base()
        driver = base.launchBrowser()
        driver.get(Constant.LumyriURL)
        driver.find_element(By.XPATH, "//a[normalize-space()='Register here!']").click()
        act_title = driver.title
        exp_title = "Lumyri"
        if act_title == exp_title:
            print("login Test passed")
        else:
            print("Login Test Failed")
        driver.quit()

def test_Signup_Ts1():
        base = Base()
        driver = base.launchBrowser()
        driver.get(Constant.LumyriURL)
        driver.find_element(By.XPATH, "//a[normalize-space()='Register here!']").click()
        # enter a valid first name and last name in each respective field
        first_name_field = driver.find_element(By.XPATH, "//input[@placeholder='First Name']")
        last_name_field = driver.find_element(By.XPATH, "//input[@placeholder='Last Name']")
        first_name_field.send_keys("Lumiry")
        last_name_field.send_keys("Project")
        email_field = driver.find_element(By.XPATH, "//input[@placeholder='Email Address']")
        email_field.send_keys("2812qaaashu@gmail.com")
        password_field = driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        confirm_password_field = driver.find_element(By.XPATH, "//input[@placeholder='Confirm Password']")
        password = "Alexa@1311"
        password_field.send_keys(password)
        confirm_password_field.send_keys(password)
        driver.implicitly_wait(5)  # wait for 5 seconds for the page to reload
        # verify that the first name and last name were saved correctly
        saved_first_name = driver.find_element(By.XPATH, "//input[@placeholder='First Name']").get_attribute("value")
        saved_last_name = driver.find_element(By.XPATH, "//input[@placeholder='Last Name']").get_attribute("value")
        assert saved_first_name == "Lumiry"
        assert saved_last_name == "Project"
        saved_email = driver.find_element(By.XPATH, "//input[@placeholder='Email Address']").get_attribute("value")
        email_regex = r"[^@]+@[^@]+\.[^@]+"
        assert re.match(email_regex, saved_email)
        saved_password = driver.find_element(By.XPATH, "//input[@placeholder='Password']").get_attribute("value")
        saved_confirm_password = driver.find_element(By.XPATH,"//input[@placeholder='Confirm Password']").get_attribute("value")
        password_regex = r"^(?=.*\d)(?=.*[a-z])(?=.*[A-Z])(?=.*[a-zA-Z]).{8,}$"
        assert re.match(password_regex, saved_password)
        assert saved_password == saved_confirm_password
        # get the values of the password and confirm password fields
        password_value = password_field.get_attribute("value")
        confirm_password_value = confirm_password_field.get_attribute("value")
        # assert if the values match and print the result
        if password_value == confirm_password_value:
            print("Password matched")
        else:
            print("Password not matched")
        driver.execute_script("window.scrollTo(0, 900)")
        driver.find_element(By.XPATH, "//span[contains(text(),'I agree to Lumyri')]").click()
        #accept_checkbox = driver.find_element(By.XPATH, "//label[@for='termAndPolicy']")
        #accept_checkbox.click()
        time.sleep(10)
        driver.find_element(By.XPATH, "//button[normalize-space()='Continue']").click()
        driver.quit()
