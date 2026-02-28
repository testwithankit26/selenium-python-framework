import time
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

import Constant
from Base import Base
from Lumyri_POM.LoginPage import LoginPage


def create_shopping_cart(driver: WebDriver):
    base = Base()
    driver = base.launchBrowser()
    driver.get(Constant.LumyriURL)
    login_page = LoginPage(driver)
    login_page.enter_username('my_username')
    login_page.enter_password('my_password')
    login_page.click_Remember_checkbox()
    login_page.click_login_button()
    driver.find_element(By.XPATH, "//span[normalize-space()='Create']").click()
    time.sleep(5)
    name_input = driver.find_element(By.XPATH, "//div[@class='modal-body']//div//input[@type='text']")
    name_input.send_keys(Constant.ApplicationName)
    button = driver.find_element(By.XPATH, "//div[@class='modal-footer']//button[@class='btn btn-primary']")
    button.click()
    time.sleep(5)
    # assert the contents of the toast popup
    toast_element = driver.find_element(By.XPATH,"//div[@class='Toastify__toast-container Toastify__toast-container--top-right']").text
    driver.implicitly_wait(10)
    assert toast_element == "Create application success"
    driver.quit()
