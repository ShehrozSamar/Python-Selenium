from selenium import webdriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from time import sleep


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.saucedemo.com/v1/")
driver.maximize_window()
driver.implicitly_wait(20)

username = driver.find_element(By.ID, "user-name").send_keys("standard_user")
password = driver.find_element(By.ID, "password").send_keys("secret_sauce")
clicklogin = driver.find_element(By.ID, "login-button").click()

select=driver.find_element(By.CLASS_NAME, "product_sort_container")
myselect=Select(select)
myselect.select_by_value("lohi")
sleep(20)