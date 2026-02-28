from selenium.webdriver.common.by import By
import time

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
        time.sleep(20)
        #assert driver.title == 'Applications | Lumyri'
        #time.sleep(20)
        #driver.find_element(By.CSS_SELECTOR, "a[class='dropdown-toggle nav-link'] img[alt='avatar']").click()
        #time.sleep(20)
        #driver.find_element(By.XPATH, "//a[normalize-space()='Sign Out']").click()