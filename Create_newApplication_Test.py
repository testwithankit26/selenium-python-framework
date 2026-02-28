from driver import driver
from selenium.webdriver.common.by import By
import time
import Constant
from Base import Base
from Lumyri_POM.CreateNewApplication import create_shopping_cart
from Lumyri_POM.DeleteNewApplication import Delete_shopping_cart
from Lumyri_POM.LoginPage import LoginPage


def test_CreateNewApplication(driver=None):
        create_shopping_cart(driver)

def test_TC3_2_TableVerify():
        base = Base()
        driver = base.launchBrowser()
        driver.get(Constant.LumyriURL)
        login_page = LoginPage(driver)
        login_page.enter_username('my_username')
        login_page.enter_password('my_password')
        login_page.click_Remember_checkbox()
        login_page.click_login_button()
        time.sleep(15)
        create_application = driver.find_element(By.XPATH, "//tbody/tr[1]/td[1]").text
        time.sleep(10)
        assert create_application == "shoppingKart"

def test_TC3_3_VerifyBySearch():
        base = Base()
        driver = base.launchBrowser()
        driver.get(Constant.LumyriURL)
        login_page = LoginPage(driver)
        login_page.enter_username('my_username')
        login_page.enter_password('my_password')
        login_page.click_Remember_checkbox()
        login_page.click_login_button()
        time.sleep(10)
        driver.find_element(By.XPATH, "//input[@placeholder='Search Application']").send_keys(Constant.ApplicationName)
        time.sleep(10)
        Search_application = driver.find_element(By.XPATH, "//div[@class='Applications_appName__PZDWN']").text
        assert Search_application == "shoppingKart"
        time.sleep(20)

def test_deleteApplication(driver=None):
        Delete_shopping_cart(driver)





