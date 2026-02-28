from selenium.webdriver.common.by import By

import Constant
from Base import Base
from Lumyri_POM.LoginPage import LoginPage


def test_forget_password():
        base = Base()
        driver = base.launchBrowser()
        driver.get(Constant.LumyriURL)
        login_page = LoginPage(driver)
        login_page.enter_username('my_username')
        login_page.enter_password('my_password')
        login_page.click_Remember_checkbox()
        login_page.click_login_button()
        driver.find_element(By.CSS_SELECTOR, ".jsx-e7fd8008d3373c76.col-auto").click()
        driver.find_element(By.CSS_SELECTOR, "input[placeholder='Email address']").send_keys("projectlumyri@gmail.com")
        driver.find_element(By.CSS_SELECTOR,"button[class='submit-btn modal-btn btn btn-primary']").click()
        driver.quit()
