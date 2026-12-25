from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from time import sleep

# Apna browser aur driver configure kar lein.
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Website khol lein.
driver.get("https://www.rediff.com/")

# Sabhi links ka ek list bana lein.
links = driver.find_elements(By.TAG_NAME,'a')

for i in links:
    print(f"this is name {i.text} in this website{i.get_attribute('href')}")

# Browser band kar dein.
driver.quit()
