from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from time import sleep
from selenium.webdriver.common.by import By



driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://admin-demo.nopcommerce.com/Admin/Order/List")
driver.maximize_window()
driver.implicitly_wait(20)


username = driver.find_element(By.ID,'Email')
username.clear()
sleep(1)
username.send_keys(" admin@yourstore.com")
sleep(1)
password = driver.find_element(By.ID,'Password')
sleep(1)
password.clear()
password.send_keys("admin")
sleep(1)
login_button = driver.find_element(By.XPATH,'/html/body/div[6]/div/div/div/div/div[2]/div[1]/div/form/div[3]/button')
login_button.click()

def is_find_elemnet(valu,path) :
    if len(driver.find_elements(by=valu,value=path)) == 0 :
        return False
    else:
        return True

i=1
while is_find_elemnet(By.XPATH,'//*[@id="orders-grid"]/tbody/tr['+str(i)+']/td[1]/input'):
    driver.find_element(By.XPATH,'//*[@id="orders-grid"]/tbody/tr['+str(i)+']/td[1]/input').click()
    sleep(1)
    i= i + 1