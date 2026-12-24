from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from time import sleep

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://m.cricbuzz.com/cricket-stats/icc-rankings/men/batting")
driver.maximize_window()


i=1
while   (By.XPATH,'/html/body/div/main/div[2]/div[1]/div/div/div[2]/div['+str(i)+']'):
    print(len(driver.find_elements(By.XPATH,'/html/body/div/main/div[2]/div[1]/div/div/div[2]/div['+str(i)+']')))
    i=i+1




