import time
import re
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

import Constant
from Base import Base
from Lumyri_POM.LoginPage import LoginPage


def test_TC1_1_Edit_Profile(driver=None):
    base = Base()
    driver = base.launchBrowser()
    driver.get(Constant.LumyriURL)
    login_page = LoginPage(driver)
    login_page.enter_username('my_username')
    login_page.enter_password('my_password')
    login_page.click_Remember_checkbox()
    login_page.click_login_button()
    time.sleep(15)
    driver.find_element(By.XPATH, "//a[@class='dropdown-toggle nav-link']//img[@alt='avatar']").click()
    driver.find_element(By.XPATH, "//a[normalize-space()='Profile']").click()
    time.sleep(10)
    Open_Profile = driver.find_element(By.XPATH, "//span[@class='pageTitle']").text
    assert Open_Profile == "Account"
    driver.find_element(By.XPATH,"//span[text()='Edit your information']").click()
    time.sleep(5)
    Profile = driver.find_element(By.XPATH, "//span[normalize-space()='Avatar']").text
    assert Profile == "Avatar"
    driver.find_element(By.XPATH, "//input[@id='firstName']").clear()
    First_Name_Field = driver.find_element(By.XPATH, "//input[@id='firstName']")
    First_Name_Field.send_keys("Thought")
    Saved_First_Name = driver.find_element(By.XPATH, "//input[@id='firstName']").get_attribute("value")
    assert Saved_First_Name == "Thought"
    driver.find_element(By.XPATH, "//input[@id='lastName']").clear()
    Last_Name_Field = driver.find_element(By.XPATH, "//input[@id='lastName']")
    Last_Name_Field.send_keys("Coders")
    Saved_Last_Name = driver.find_element(By.XPATH, "//input[@id='lastName']").get_attribute("value")
    assert Saved_Last_Name == ("Coders")
    driver.find_element(By.XPATH, "//input[@id='phone']").clear()
    Phone_field = driver.find_element(By.XPATH, "//input[@id='phone']")
    Phone_field.send_keys("9876543210")
    Saved_Phone_Field = driver.find_element(By.XPATH, "//input[@id='phone']").get_attribute("value")
    assert Saved_Phone_Field == ("9876543210")
    driver.find_element(By.XPATH, "//input[@id='email']").clear()
    Email_field = driver.find_element(By.XPATH, "//input[@id='email']")
    Email_field.send_keys("lumyricoders@gmail.com")
    Saved_Email_field = driver.find_element(By.XPATH, "//input[@id='email']").get_attribute("value")
    Email_Regex = r"[^@]+@[^@]+\.[^@]+"
    assert re.match(Email_Regex, Saved_Email_field)
    driver.execute_script("window.scrollTo(0, 900)")
    address = driver
    driver.find_element(By.XPATH, " //div[@class=' css-ackcql']")
    address.click()
    driver.find_element(By.XPATH, "//div[@class=' css-ackcql']").send_keys("India")                                                                                                                                                  I7YYN/