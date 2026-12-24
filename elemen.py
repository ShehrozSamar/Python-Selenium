from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from time import sleep
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://alnafi.com/")
driver.maximize_window()
clickstartlogin=driver.find_element(By.__class__,"py-2 px-4 whitespace-nowrap btn-light text-base font-sans")
clickstartlogin.click()
myusername= driver.find_element(By.__name__,"email")
myusername.send_keys("coursesinfo9@gmail.com")
mypassword= driver.find_element(By.__name__,"password")
mypassword.send
login=driver.find_element(By.__class__,""w-full md:py-4 py-3 bg-Bluish text-white disabled:bg-blackCow"")
login.click()
sleep(30)