from selenium import webdriver
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
import time

firefox_options = webdriver.FirefoxOptions()
firefox_options.add_argument('--headless')

# Initialize the Firefox browser with the specified options
driver = webdriver.Firefox(service=Service(GeckoDriverManager().install(), options=firefox_options))

# Navigate to the desired URL
driver.get('https://coinmarketcap.com/currencies/bitcoin/')
time.sleep(2)  # Wait for the page to load

# Maximize the window (not necessary in headless mode, but you can still do it)
driver.maximize_window()

# Take a screenshot
driver.save_screenshot('bitcoin_img.png')
print("Bitcoin Image")

# Close the browser
driver.quit()
