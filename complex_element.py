from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from time import sleep


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get('https://www.flipkart.com/')
driver.maximize_window()
driver.implicitly_wait(10)

#new = driver.find_element(By.XPATH, '/html/body/div[4]/div[2]/object/a[2]').click()

menu = driver.find_element(By.XPATH, '//*[@id="container"]/div/div[1]/div/div/div/div/div[1]/div/div[1]/div/div[2]/div[1]/div/div[1]/div/div/div/div/div[1]/div[1]/div/div/span')
actio =ActionChains(driver)
actio.move_to_element(menu).perform()
click = driver.find_element(By.XPATH, '/html/body/div[4]/div[2]/object/a[3]').click()
slider = driver.find_element(By.XPATH, '//*[@id="container"]/div/div[3]/div/div[1]/div[2]/div/div/section[2]/div[3]/div[1]')
actions = ActionChains(driver)
actions.drag_and_drop_by_offset(slider,-50,0).perform()  
sleep(30)