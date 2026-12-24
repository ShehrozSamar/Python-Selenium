from selenium import webdriver
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service

# create a new instance of the Firefox driver
driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))


# navigate to the webpage you want to screenshot
driver.get('https://alnafi.com/')
driver.maximize_window()

# get the size of the webpage
total_width = driver.execute_script("return Math.max(document.body.scrollWidth, document.documentElement.scrollWidth)")
total_height = driver.execute_script("return Math.max(document.body.scrollHeight, document.documentElement.scrollHeight)")

# set the window size to match the webpage size
driver.set_window_size(total_width, total_height)

# take a screenshot of the entire page
driver.save_screenshot('ascreenshot.png')

# close the driver
driver.quit()