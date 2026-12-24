import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager


driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))

driver.get('https://m.cricbuzz.com/cricket-stats/icc-rankings/men/batting')
driver.maximize_window()
driver.implicitly_wait(5)

rows_data = driver.find_elements(By.XPATH,'/html/body/div[1]/main/div[2]/div[1]/div/div/div[2]/div')
total_rows_data = len(rows_data)


cols_data = driver.find_elements(By.XPATH,'/html/body/div[1]/main/div[2]/div[1]/div/div/div[2]/div[2]/div')
total_cols_data = len(cols_data)


for i in rows_data:
    print(f"this is name {i.text.split('\n').split('--' '')} ")
#print("Total rows are : ",total_rows_data, "and Total columns are : ",total_cols_data)
time.sleep(3)
driver.quit()