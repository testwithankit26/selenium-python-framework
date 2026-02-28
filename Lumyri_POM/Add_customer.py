import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
import Constant
from Base import Base
from Lumyri_POM.AddRoute import Create_AddRouutes
from Lumyri_POM.CreateNewApplication import create_shopping_cart
from Lumyri_POM.LoginPage import LoginPage


def Add_Customer(driver: WebDriver):
    create_shopping_cart(driver)
    Create_AddRouutes(driver)
    base = Base()
    driver = base.launchBrowser()
    driver.get(Constant.LumyriURL)
    login_page = LoginPage(driver)
    login_page.enter_username('my_username')
    login_page.enter_password('my_password')
    login_page.click_Remember_checkbox()
    login_page.click_login_button()
    driver.find_element(By.XPATH, "//a[normalize-space()='Select Application']").click()
    driver.find_element(By.XPATH,"//div[@class='sc-a94d45a6-0 TrtEO']//input[@placeholder='Search Application']").send_keys(Constant.ApplicationName)
    driver.find_element(By.XPATH, "//div[@class='sc-a94d45a6-3 hAQjQT']//a[1]").click()
    driver.find_element(By.XPATH, "//span[normalize-space()='Customers']").click()
    driver.find_element(By.XPATH, "//span[@class='sc-a13e81ae-2 iZRyOF']").click()
    driver.find_element(By.XPATH, "//div[@class='sc-a13e81ae-3 cKXGmp']").click()
    driver.find_element(By.XPATH, "//input[@id='firstName']").send_keys("Ajeet")
    driver.find_element(By.XPATH, "//input[@id='lastName']").send_keys("QA")
    driver.find_element(By.XPATH, "//input[@id='phone']").send_keys("9621857865")
    driver.find_element(By.XPATH, "//input[@id='email']").send_keys("qaajeet@gmail.com")
    Address = driver.find_element(By.XPATH, "//input[@placeholder='Enter Home Address']")
    Address.send_keys(Constant.CustomerAddress)
    driver.find_element(By.XPATH, "//div[text()='Government Hospital, Bangalore, KA, India'][1]").click()
    Address.send_keys(Keys.TAB)
    time.sleep(10)
    # SelectLebels = driver.find_element(By.XPATH, "//div[@class=' css-i79ozd-control']")
    # SelectLebels.send_keys("Test")
    # SelectLebels.send_keys(Keys.TAB)
    # driver.fullscreen_window()
    driver.find_element(By.XPATH, "//button[text()='Add Customer']").send_keys(Keys.ENTER)
    time.sleep(20)
    #custmerList = driver.find_element(By.XPATH, "//td[@class='sc-bcdff610-18 fNnGuE']")
    #assert "Ajeet QA" == custmerList.text
    driver.quit()

