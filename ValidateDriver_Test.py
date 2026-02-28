import time
from selenium.webdriver.common.by import By

import Constant
from Base import Base
from Lumyri_POM.LoginPage import LoginPage


def test_login_valid():
        base = Base()
        driver = base.launchBrowser()
        driver.get(Constant.LumyriURL)
        login_page = LoginPage(driver)
        login_page.enter_username('my_username')
        login_page.enter_password('my_password')
        login_page.click_Remember_checkbox()
        login_page.click_login_button()
        #driver.find_element(By.XPATH, "//a[normalize-space()='Select Application']").click()
        #time.sleep(10)
        #driver.find_element(By.XPATH,"//div[@class='sc-a94d45a6-0 TrtEO']//input[@placeholder='Search Application']").send_keys("shopingKart")
        #driver.find_element(By.XPATH, "//div[@class='sc-a94d45a6-3 hAQjQT']//a[1]").click()
        #time.sleep(10)
        driver.find_element(By.XPATH, "//span[normalize-space()='Drivers']").click()
        time.sleep(10)
        Verify_page = driver.find_element(By.XPATH, "//span[@class='sc-97ab38e3-3 ilufpH']").text
        assert Verify_page == "List of Drivers"
        Verify_label1 = driver.find_element(By.XPATH, "//label[normalize-space()='Driver Name']").text
        assert Verify_label1 == "Driver Name"
        Verify_label2 = driver.find_element(By.XPATH, "//label[normalize-space()='Phone Number']").text
        assert Verify_label2 == "Phone Number"
        Verify_label3 = driver.find_element(By.XPATH, "//label[normalize-space()='Email Address']").text
        assert Verify_label3 == "Email Address"
        Verify_label4 = driver.find_element(By.XPATH, "//label[normalize-space()='Home Address']").text
        assert Verify_label4 == "Home Address"
        driver.find_element(By.XPATH, "//input[@placeholder='Search']").send_keys("test")
        search_results = driver.find_element(By.XPATH, "//span[@class='sc-97ab38e3-3 ilufpH']").text
        for result in search_results:
          print(result)
        driver.quit()