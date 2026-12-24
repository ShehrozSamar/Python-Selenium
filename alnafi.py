from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from time import sleep


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.amazon.com/")
driver.implicitly_wait(20)
driver.maximize_window()


search=driver.find_elements(By.TAG_NAME,"a")
print(len(search))
for links in search:
   print(f"this is course name {links.text} and attribute is this  {links.get_attribute("href")}")


driver.save_screenshot("alnafi.png")
sleep(10)