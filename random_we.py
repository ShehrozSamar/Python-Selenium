from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from time import sleep


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://alnafi.com/")
driver.implicitly_wait(20)
driver.maximize_window()

def elements(definevalue,path):
   try:
      driver.find_elements(definevalue,path)
      return True
   except:
      return False

print(elements(By.XPATH,'//*[@id="__nuxt"]/div/div[4]/div[2]/div/div/div/div'))
print(elements(By.TAG_NAME,'shahroz'))
print(elements(By.__name__,'dfk'))


#courses=driver.find_elements(By.XPATH,'//*[@id="__nuxt"]/div/div[4]/div[2]/div/div/div/div[1]/button[2]')
#print(len(courses))
#for i in courses:
 #  print(f"Language is this {i.text.upper()} and attribute is this  {i.get_attribute("href")}")

#sleep(10)