from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

import Constant
from Base import Base
from Lumyri_POM.Addrole import Add_ROLE
from Lumyri_POM.AdministratorsPage import Administrators_Page
from Lumyri_POM.LoginPage import LoginPage


def test_Administrators():
        base = Base()
        driver = base.launchBrowser()
        driver.get(Constant.LumyriURL)
        login_page = LoginPage(driver)
        login_page.enter_username('my_username')
        login_page.enter_password('my_password')
        login_page.click_Remember_checkbox()
        login_page.click_login_button()
        time.sleep(10)
        driver.find_element(By.CSS_SELECTOR, "a[class='dropdown-toggle nav-link'] img[alt='avatar']").click()
        driver.find_element(By.XPATH, "//a[normalize-space()='Administrators']").click()
        Administratitors_page_title = driver.find_element(By.XPATH,"//div[@class='sc-d43f01c1-0 kjAbWo row']//div[@class='col']").text
        assert Administratitors_page_title == "Administrators:"
        driver.quit()
def test_TS_3_1AdministratorsInvite(driver=None):
        Add_ROLE(driver)
        base = Base()
        driver = base.launchBrowser()
        driver.get(Constant.LumyriURL)
        login_page = LoginPage(driver)
        login_page.enter_username('my_username')
        login_page.enter_password('my_password')
        login_page.click_Remember_checkbox()
        login_page.click_login_button()
        time.sleep(10)
        driver.find_element(By.CSS_SELECTOR, "a[class='dropdown-toggle nav-link'] img[alt='avatar']").click()
        driver.find_element(By.XPATH, "//a[normalize-space()='Administrators']").click()
        driver.find_element(By.XPATH, "//button[@class='btn btn-primary btn-lg']").click()
        time.sleep(10)
        Verify_page = driver.find_element(By.XPATH, "//div[@class='modal-title h4']").text
        time.sleep(10)
        assert Verify_page == "Invite new Administrator"
        AdministratorsPage = Administrators_Page(driver)
        AdministratorsPage.enter_firstname('my_firstname')
        AdministratorsPage.enter_lastname('my_lastname')
        AdministratorsPage.enter_email('my_email')
        dropdown = driver.find_element(By.XPATH, "//select[@name='roleId']")
        select = Select(dropdown)
        select.select_by_visible_text('QA')
        AdministratorsPage.click_Submit_button()
        time.sleep(10)
        driver.quit()

def test_TS_3_2AdministratorsInvitation_Verify():
        base = Base()
        driver = base.launchBrowser()
        driver.get(Constant.LumyriURL)
        login_page = LoginPage(driver)
        login_page.enter_username('my_username')
        login_page.enter_password('my_password')
        login_page.click_Remember_checkbox()
        login_page.click_login_button()
        time.sleep(10)
        driver.find_element(By.CSS_SELECTOR, "a[class='dropdown-toggle nav-link'] img[alt='avatar']").click()
        driver.find_element(By.XPATH, "//a[normalize-space()='Administrators']").click()
        driver.find_element(By.XPATH, "//div[contains(text(),'Invite')]").click()
        Verify_invitation = driver.find_element(By.XPATH,"//body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/div[1]/div[1]/div[2]/table[1]/tbody[1]/tr[1]/td[6]").text
        assert Verify_invitation == "PENDING"

def test_TS_3_4AdministratorsInvitation_Delete():
        base = Base()
        driver = base.launchBrowser()
        driver.get(Constant.LumyriURL)
        login_page = LoginPage(driver)
        login_page.enter_username('my_username')
        login_page.enter_password('my_password')
        login_page.click_Remember_checkbox()
        login_page.click_login_button()
        time.sleep(10)
        driver.find_element(By.CSS_SELECTOR, "a[class='dropdown-toggle nav-link'] img[alt='avatar']").click()
        driver.find_element(By.XPATH, "//a[normalize-space()='Administrators']").click()
        driver.find_element(By.XPATH, "//div[contains(text(),'Invite')]").click()
        driver.find_element(By.XPATH, "//tbody/tr[1]/td[7]/div[1]/a[1]//*[name()='svg']").click()
        driver.find_element(By.XPATH, " //a[normalize-space()='Delete']").click()
        time.sleep(5)
        Verify_delete = driver.find_element(By.XPATH, "//div[@class='modal-title h4']").text
        assert Verify_delete == "Delete"
        button = driver.find_element(By.XPATH, "//div[@class='text-end col']")
        assert button.is_enabled(), 'Button is disabled'
        driver.find_element(By.XPATH, "//button[normalize-space()='Delete']").click()
        time.sleep(3)
        Delete_popup = driver.find_element(By.XPATH,"//div[@class='Toastify__toast-container Toastify__toast-container--top-right']").text
        assert Delete_popup == "Delete Administrators Success"


