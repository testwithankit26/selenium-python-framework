import time
from selenium.webdriver.common.by import By

import Constant
from Base import Base
from Lumyri_POM.DeleteNewApplication import Delete_shopping_cart
from Lumyri_POM.LoginPage import LoginPage


def test_TC3_1_Create_lables(driver=None):
    #create_shopping_cart(driver)
    base = Base()
    driver = base.launchBrowser()
    driver.get(Constant.LumyriURL)
    login_page = LoginPage(driver)
    login_page.enter_username('my_username')
    login_page.enter_password('my_password')
    login_page.click_Remember_checkbox()
    login_page.click_login_button()
    driver.find_element(By.XPATH, "//a[normalize-space()='Select Application']").click()
    driver.find_element(By.XPATH,"//div[@class='sc-a94d45a6-0 TrtEO']//input[@placeholder='Search Application']").send_keys(Constant.ApplicationName)
    driver.find_element(By.XPATH, "//div[@class='sc-a94d45a6-3 hAQjQT']//a[1]").click()
    #driver.find_element(By.XPATH, "//span[normalize-space()='GAUTAM TEST']").click()
    time.sleep(10)
    driver.find_element(By.XPATH, "//span[normalize-space()='Labels']").click()
    time.sleep(10)
    labels=driver.find_element(By.XPATH, "//span[text()='List of Labels']").text
    assert labels == "List of Labels"
    driver.find_element(By.XPATH, "//span[@class='sc-a13e81ae-2 bbqcJb']").click()
    time.sleep(10)
    driver.find_element(By.XPATH, "//input[@id='name']").send_keys("name of lable")
    driver.find_element(By.XPATH, "//input[@id='description']").send_keys("lable description")
    driver.find_element(By.XPATH, "//button[normalize-space()='Create']").click()
    time.sleep(10)
    driver.quit()

def test_TC3_2_Verify_lables():
    base = Base()
    driver = base.launchBrowser()
    driver.get(Constant.LumyriURL)
    login_page = LoginPage(driver)
    login_page.enter_username('my_username')
    login_page.enter_password('my_password')
    login_page.click_Remember_checkbox()
    login_page.click_login_button()
    time.sleep(15)
    driver.find_element(By.XPATH, "//a[normalize-space()='Select Application']").click()
    driver.find_element(By.XPATH,"//div[@class='sc-a94d45a6-0 TrtEO']//input[@placeholder='Search Application']").send_keys(Constant.ApplicationName)
    driver.find_element(By.XPATH, "//div[@class='sc-a94d45a6-3 hAQjQT']//a[1]").click()
    #driver.find_element(By.XPATH, "//span[normalize-space()='GAUTAM TEST']").click()
    time.sleep(10)
    driver.find_element(By.XPATH, "//span[normalize-space()='Labels']").click()
    time.sleep(10)
    labels = driver.find_element(By.XPATH, "//span[text()='List of Labels']").text
    assert labels == "List of Labels"
    driver.find_element(By.XPATH, "//input[@placeholder='Search']").send_keys("name of lable")
    lable = driver.find_element(By.XPATH, "//label[normalize-space()='name of lable']").text
    assert lable == "name of lable"
    driver.quit()
    Delete_shopping_cart(driver)
