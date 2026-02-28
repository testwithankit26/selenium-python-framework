from selenium import webdriver
import time
from selenium.webdriver.common.by import By

import Constant
from Base import Base
from Lumyri_POM.LoginPage import LoginPage


def test_Billing():
    base = Base()
    driver = base.launchBrowser()
    driver.get(Constant.LumyriURL)
    login_page = LoginPage(driver)
    login_page.enter_username('my_username')
    login_page.enter_password('my_password')
    login_page.click_Remember_checkbox()
    login_page.click_login_button()
    driver.find_element(By.XPATH, "//a[@class='dropdown-toggle nav-link']//img[@alt='avatar']").click()
    driver.find_element(By.XPATH, "//a[normalize-space()='Billing']").click()
    time.sleep(2)
    driver.find_element(By.XPATH, "//div[text()='Payment History']").click()
    time.sleep(2)
    driver.find_element(By.XPATH, "//div[@class='nav-link Payment_tabItem__G4TX8 Payment_active___ePZP']").click()
    verify_payment_count = driver.find_element(By.XPATH, "//div[@class='Payment_countDocument__mvwKN']").text
    assert verify_payment_count == "0 Results"
    verify_payment_filter= driver.find_element(By.XPATH, "//div[@class='Payment_filterOption__eTgAm']").text
    assert verify_payment_filter == "Payment Method"
    driver.quit()