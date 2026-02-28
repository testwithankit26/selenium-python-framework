import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver

import Constant
from Base import Base
from Lumyri_POM.LoginPage import LoginPage


def Add_ROLE(driver: WebDriver):
    base = Base()
    driver = base.launchBrowser()
    driver.get(Constant.LumyriURL)
    login_page = LoginPage(driver)
    login_page.enter_username('my_username')
    login_page.enter_password('my_password')
    login_page.click_Remember_checkbox()
    login_page.click_login_button()
    time.sleep(10)
    driver.find_element(By.XPATH, "//div[contains(text(),'Roles')]").click()
    driver.find_element(By.XPATH, "//span[contains(.,'Create role')]").click()
    driver.find_element(By.XPATH, "//input[contains(@type,'text')]").send_keys("QA")
    driver.find_element(By.XPATH, "(//input[@type='checkbox'])[1]").click()
    driver.find_element(By.XPATH, "(//input[@type='checkbox'])[3]").click()
    driver.find_element(By.XPATH, "(//input[@type='checkbox'])[5]").click()
    driver.find_element(By.XPATH, "(//input[@type='checkbox'])[7]").click()
    htmlelement = driver.find_element_by_tag_name('html')
    htmlelement.send_keys(Keys.END)
    time.sleep(5)
    driver.find_element(By.XPATH, "(//input[@type='checkbox'])[9]").click()
    driver.find_element(By.XPATH, "(//input[@type='checkbox'])[11]").click()
    driver.find_element(By.XPATH, "(//input[@type='checkbox'])[13]").click()
    driver.find_element(By.XPATH, "(//input[@type='checkbox'])[15]").click()
    driver.find_element(By.XPATH, "(//input[@type='checkbox'])[17]").click()
    driver.find_element(By.XPATH, "(//input[@type='checkbox'])[19]").click()
    driver.find_element(By.XPATH, "//button[@id='dropdown-basic']").click()
    driver.find_element(By.XPATH, "//a[normalize-space()='All application']").click()
    htmlelement = driver.find_element_by_tag_name('html')
    htmlelement.send_keys(Keys.END)
    time.sleep(2)
    driver.find_element(By.XPATH, "//button[normalize-space()='Save']").click()
    driver.quit()