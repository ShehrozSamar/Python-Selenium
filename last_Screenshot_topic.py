from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time

#firefox_options = webdriver.FirefoxOptions()
#firefox_options.add_argument('--headless')

# Initialize the Firefox browser with the specified options
driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))

# Navigate to the desired URL
driver.get('https://alnafi.cloud/auth/signup')
time.sleep(2)  # Wait for the page to load

# Maximize the window (not necessary in headless mode, but you can still do it)
driver.maximize_window()
full_name = driver.find_element(By.ID, 'fullName')
email_new = driver.find_element(By.ID,'email')

driver.execute_script("arguments[0].setAttribute('style','background: yellow; border:2px solid red;');", full_name)
driver.execute_script("arguments[0].setAttribute('style','background: yellow; border:2px solid red;');", email_new)

# Take a screenshot
driver.save_screenshot('newest_screenshot.png')
print("Bitcoin Image")

# Close the browser
driver.quit()
