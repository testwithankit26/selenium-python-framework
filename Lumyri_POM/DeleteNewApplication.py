import time
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

import Constant
from Base import Base
from Lumyri_POM.LoginPage import LoginPage


def Delete_shopping_cart(driver: WebDriver):
    base = Base()
    driver = base.launchBrowser()
    driver.get(Constant.LumyriURL)
    login_page = LoginPage(driver)
    login_page.enter_username('my_username')
    login_page.enter_password('my_password')
    login_page.click_Remember_checkbox()
    login_page.click_login_button()
    time.sleep(5)
    driver.find_element(By.XPATH, "//input[@placeholder='Search Application']").send_keys(Constant.ApplicationName)
    Search_application = driver.find_element(By.XPATH, "//div[@class='Applications_appName__PZDWN']").text
    assert Search_application == "shoppingKart"
    driver.find_element(By.XPATH, "//span[@class='Applications_moreIcon__67X7j']").click()
    time.sleep(2)
    driver.find_element(By.XPATH, "//span[normalize-space()='Delete']").click()
    Verify_deleteApplication = driver.find_element(By.XPATH, "//div[@class='modal-title h4']").text
    assert Verify_deleteApplication == "Delete Application?"
    driver.find_element(By.XPATH, "//input[@placeholder='shoppingKart']").send_keys(Constant.ApplicationName)
    driver.find_element(By.XPATH, "//button[normalize-space()='Delete']").click()
    time.sleep(3)
    tost_popup = driver.find_element(By.XPATH, "//div[@class='Toastify']/div")
    assert "Delete application success" == tost_popup.text
    driver.quit()