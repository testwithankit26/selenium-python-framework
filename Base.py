import urllib3
from selenium import webdriver
from selenium.webdriver.common.by import By

from Lumyri_POM.ChromeDriver import setup_driver


class Base:

    def launchBrowser(self):
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
        driver = setup_driver()
        driver.maximize_window()
        driver.implicitly_wait(45)
        driver.set_page_load_timeout(60)
        return driver

    def closeBrowser(self, driver):
        driver.close()

    def clickUsingJS(self, driver, xpath):
        element = driver.find_element(By.XPATH, xpath)
        driver.execute_script("arguments[0].click();", element)

