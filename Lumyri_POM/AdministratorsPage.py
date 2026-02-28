from selenium.webdriver.common.by import By
class Administrators_Page:
    def __init__(self, driver):

        self.FirstNaame_field = driver.find_element(By.XPATH, "//input[@name='firstName']")
        self.LastName_field = driver.find_element(By.XPATH, "//input[@name='lastName']")
        self.Email_field = driver.find_element(By.XPATH, "//input[@name='email']")
        self.Submit_button = driver.find_element(By.XPATH,  "//button[@type='submit']")

    def enter_firstname(self, firstname):
        self.FirstNaame_field.send_keys("FirstName")

    def enter_lastname(self, Lastname):
        self.LastName_field.send_keys("LastName")

    def enter_email(self, email):
        self.Email_field.send_keys("edriceembe@gmail.com")

    def click_Submit_button(self):
        self.Submit_button.click()