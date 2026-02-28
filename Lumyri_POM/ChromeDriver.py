from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

def setup_driver():
    # Set up the Chrome driver with WebDriverManager
    driver = webdriver.Chrome(ChromeDriverManager().install())
    return driver