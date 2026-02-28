import time
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import Constant
from Base import Base
from Lumyri_POM.LoginPage import LoginPage


def test_TC1_1_Add_New_Card():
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
    driver.find_element(By.XPATH, "//div[normalize-space()='Payment Methods']").click()
    element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//div[@class='col-4']//a[@href='#']//*[name()='svg']"))
    )
    driver.execute_script("arguments[0].scrollIntoView();", element)
    time.sleep(3)
    driver.find_element(By.XPATH,"//div[@class='col-4']//a[@href='#']//*[name()='svg']").click()


    Add_New_Cards = driver.find_element(By.XPATH, "//div[@class='modal-title h4']").text
    assert Add_New_Cards == "Add New Card"
    Card_Number = driver.find_element(By.XPATH, "//input[@name='cardNumber']")
    Card_Number.send_keys("4111111111111111")
    Name_On_Card = driver.find_element(By.XPATH, "//input[@name='cardName']")
    Name_On_Card.send_keys("TONY STARK")
    Saved_Cardname = driver.find_element(By.XPATH, "//input[@name='cardName']").get_attribute("value")
    assert Saved_Cardname == "TONY STARK"
    driver.find_element(By.XPATH, "//input[@name='expiry']").click()
    Expiry = driver.find_element(By.XPATH, "//input[@name='expiry']")
    Expiry.send_keys("122026")
    driver.find_element(By.XPATH, "//select[@name='country']").click()
    Country = driver.find_element(By.XPATH, "//option[normalize-space()='India']")
    Country.click()
    CVV = driver.find_element(By.XPATH, "//input[@name='cvv']")
    CVV.send_keys("987")
    First_Name_Field = driver.find_element(By.XPATH, "//input[@name='firstName']")
    First_Name_Field.send_keys("Tony")
    Saved_First_Name = driver.find_element(By.XPATH, "//input[@name='firstName']").get_attribute("value")
    assert Saved_First_Name == "Tony"
    Last_Name_Field = driver.find_element(By.XPATH, "//input[@name='lastName']")
    Last_Name_Field.send_keys("Stark")
    Saved_Last_Name = driver.find_element(By.XPATH, "//input[@name='lastName']").get_attribute("value")
    assert Saved_Last_Name == "Stark"
    driver.find_element(By.XPATH, "//input[@name='street']").send_keys("Road Number 71, Vivek Vihar")
    driver.find_element(By.XPATH, "//input[@name='aptNumber']").send_keys("56")
    driver.find_element(By.XPATH, "//select[@name='stateCode']").click()
    driver.find_element(By.XPATH, "//option[@value='DL']").click()
    driver.find_element(By.XPATH, "//input[@name='zipCode']").send_keys("110032")
    driver.find_element(By.XPATH, "//button[normalize-space()='Continue']").click()
    time.sleep(10)
    driver.quit()



