import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import Constant
from Base import Base
from Lumyri_POM.CreateNewApplication import create_shopping_cart
from Lumyri_POM.LoginPage import LoginPage


def test_AddNewRoutes(driver=None):
    create_shopping_cart(driver)
    base = Base()
    driver = base.launchBrowser()
    driver.get(Constant.LumyriURL)
    login_page = LoginPage(driver)
    login_page.enter_username('my_username')
    login_page.enter_password('my_password')
    login_page.click_Remember_checkbox()
    login_page.click_login_button()
    time.sleep(15)
    create_shopping_cart(driver)
    driver.find_element(By.XPATH, "//input[@placeholder='Search Application']").send_keys(Constant.ApplicationName)
    driver.find_element(By.XPATH, "//tbody/tr[1]/td[1]").click()
    time.sleep(10)
    assert "Tickets" == driver.title
    driver.find_element(By.XPATH, "//span[text()='Add New Route']").click()
    time.sleep(5)
    sheduleD = driver.find_element(By.XPATH, "//div[@class='mb-3']//div[@class='react-datepicker-wrapper']")
    sheduleD.click()
    time.sleep(5)
    driver.find_element(By.XPATH, "//div[@class='mb-3']//div[@class='sc-acd9b8-2 foNwbJ']//*[name()='svg']").click()
    time.sleep(3)
    Date = driver.find_element(By.XPATH, "(//input[@class='is-invalid react-datepicker-ignore-onclickoutside'])[1]")
    Date.send_keys(Constant.sheduleDate)
    Date.send_keys(Keys.ENTER)
    time.sleep(5)
    Route_Name = driver.find_element(By.XPATH, "//input[@name='routeName']")
    Route_Name.click()
    Route_Name.send_keys("Saint Roche")
    Driver=driver.find_element(By.XPATH, "//input[@name='agentId']")
    Driver.click()
    driver.find_element(By.XPATH, "//label[normalize-space()='Selena Graham']").click()
    Origin=driver.find_element(By.XPATH, "//input[@name='originAddress']")
    Origin.click()
    time.sleep(10)
    Origin.send_keys("canada")
    time.sleep(15)
    driver.find_element(By.XPATH, "//div[text()='La Cañada De Urdaneta Municipality, ZU, Venezuela']").click()
    Destination=driver.find_element(By.XPATH, "//input[@name='destinationAddress']")
    Destination.click()
    time.sleep(10)
    Destination.send_keys("canada")
    time.sleep(15)
    driver.find_element(By.XPATH, "//div[text()='La Cañada De Urdaneta Municipality, ZU, Venezuela']").click()
    sheduleD = driver.find_element(By.XPATH, "//div[@class='mb-3']//div[@class='react-datepicker-wrapper']")
    sheduleD.click()
    time.sleep(5)
    driver.find_element(By.XPATH, "//div[@class='mb-3']//div[@class='sc-acd9b8-2 foNwbJ']//*[name()='svg']").click()
    time.sleep(3)
    Date = driver.find_element(By.XPATH, "(//input[@class='is-invalid react-datepicker-ignore-onclickoutside'])[1]")
    Date.send_keys(Constant.sheduleDate)
    Date.send_keys(Keys.ENTER)
    driver.find_element(By.XPATH, "//button[normalize-space()='Create Route']").click()
    time.sleep(5)
    Successfull=driver.find_element(By.XPATH, "//div[@class='Toastify']/div")
    assert "Create Route successfully!" == Successfull.text
    Delete_shopping_cart(driver)







