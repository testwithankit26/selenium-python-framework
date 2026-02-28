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
        time.sleep(10)
        driver.find_element(By.XPATH, "//a[@class='dropdown-toggle nav-link']//img[@alt='avatar']").click()
        driver.find_element(By.XPATH, "//a[normalize-space()='Billing']").click()
        Verify_Billing_Information = driver.find_element(By.XPATH,"//h4[normalize-space()='Billing Information']").text
        assert Verify_Billing_Information == "Billing Information"
        Verify_Payment_Methods = driver.find_element(By.XPATH, "//div[normalize-space()='Payment Methods']").text
        assert Verify_Payment_Methods == "Payment Methods"
        Verify_Payment_History = driver.find_element(By.XPATH, "//div[normalize-space()='Payment History']").text
        assert Verify_Payment_History == "Payment History"
        Verify_Statistics = driver.find_element(By.XPATH, "//div[normalize-space()='Statistics']").text
        assert Verify_Statistics == "Statistics"
        time.sleep(10)
def test_billing_page():
        base = Base()
        driver = base.launchBrowser()
        driver.get(Constant.LumyriURL)
        login_page = LoginPage(driver)
        login_page.enter_username('my_username')
        login_page.enter_password('my_password')
        login_page.click_Remember_checkbox()
        login_page.click_login_button()
        time.sleep(10)
        driver.find_element(By.XPATH, "//a[@class='dropdown-toggle nav-link']//img[@alt='avatar']").click()
        driver.find_element(By.XPATH, "//a[normalize-space()='Billing']").click()
        verify_first_name=driver.find_element(By.XPATH, "//label[normalize-space()='First Name']").text
        assert verify_first_name == "First Name"
        verify_last_name = driver.find_element(By.XPATH, "//label[normalize-space()='Last Name']").text
        assert verify_last_name == "Last Name"
        verify_phone_number = driver.find_element(By.XPATH, "//label[normalize-space()='Phone Number']").text
        assert verify_phone_number == "Phone Number"
        verify_country = driver.find_element(By.XPATH, "//label[normalize-space()='Country/Region']").text
        assert verify_country == "Country/Region"
        verify_address = driver.find_element(By.XPATH, "//label[normalize-space()='Address']").text
        assert verify_address == "Address"
        verify_Postal_Code = driver.find_element(By.XPATH, "//label[normalize-space()='Postal Code']").text
        assert verify_Postal_Code == "Postal Code"
        verify_Province = driver.find_element(By.XPATH, "//label[normalize-space()='Province']").text
        assert verify_Province == "Province"
        verify_city = driver.find_element(By.XPATH, "//label[contains(text(),'City')]").text
        assert verify_city == "City"
        verify_Organization = driver.find_element(By.XPATH, "//label[contains(text(),'Organization')]").text
        assert verify_Organization == "Organization"
        verify_Tax_ID = driver.find_element(By.XPATH, "//label[contains(text(),'Tax ID')]").text
        assert verify_Tax_ID == "Tax ID"
        verify_save_button = driver.find_element(By.XPATH, "//button[contains(text(),'Save')]").text
        assert verify_save_button == "Save"
        driver.quit()