import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC

import Constant
from Base import Base
from Lumyri_POM.Add_customer import Add_Customer
from Lumyri_POM.LoginPage import LoginPage


def test_NewTickets(driver=None):
    Add_Customer(driver)
    base = Base()
    driver = base.launchBrowser()
    driver.get(Constant.LumyriURL)
    login_page = LoginPage(driver)
    login_page.enter_username('my_username')
    login_page.enter_password('my_password')
    login_page.click_Remember_checkbox()
    login_page.click_login_button()
    time.sleep(10)
    driver.find_element(By.XPATH, "//a[normalize-space()='Select Application']").click()
    driver.find_element(By.XPATH, "//div[@class='sc-a94d45a6-0 TrtEO']//input[@placeholder='Search Application']").send_keys(Constant.ApplicationName)
    driver.find_element(By.XPATH, "//div[@class='sc-a94d45a6-3 hAQjQT']//a[1]").click()
    driver.find_element(By.XPATH, "//span[text()='Add New Ticket']").click()
    time.sleep(2)
    sheduleD = driver.find_element(By.XPATH, "//div[@class='mb-3']//div[@class='react-datepicker-wrapper']")
    sheduleD.click()
    time.sleep(5)
    Date = driver.find_element(By.XPATH, "//div[@class='mb-3']//input[@name='scheduleDate']")
    Date.send_keys(Constant.sheduleDate)
    Date.send_keys(Keys.ENTER)
    driver.find_element(By.XPATH, "//div[@type='AUTOMATIC']").click()
    driver.refresh()
    time.sleep(3)
    driver.find_element(By.XPATH, "//span[text()='Add New Ticket']").click()
    time.sleep(2)
    sheduleD = driver.find_element(By.XPATH, "//div[@class='mb-3']//div[@class='react-datepicker-wrapper']")
    sheduleD.click()
    time.sleep(5)
    Date = driver.find_element(By.XPATH, "//div[@class='mb-3']//input[@name='scheduleDate']")
    Date.send_keys(Constant.sheduleDate)
    Date.send_keys(Keys.ENTER)
    driver.find_element(By.XPATH, "//div[@type='AUTOMATIC']").click()
    time.sleep(5)
    Customer_Name=driver.find_element(By.XPATH, "(//div[contains(@class,'css-1wxk67x-control')])[2]")
    Customer_Name.click()
    time.sleep(5)
    driver.find_element(By.XPATH, "//div[@id='react-select-3-option-0']").click()
    time.sleep(5)
    htmlelement = driver.find_element_by_tag_name('html')
    htmlelement.send_keys(Keys.TAB)
    htmlelement.send_keys(Constant.CustomerAddress)
    time.sleep(3)
    htmlelement = driver.find_element_by_tag_name('html')
    htmlelement.send_keys(Keys.TAB)
    time.sleep(2)
    driver.find_element(By.XPATH, "//button[text()='Create Ticket']").click()
    time.sleep(10)















