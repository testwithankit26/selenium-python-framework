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
