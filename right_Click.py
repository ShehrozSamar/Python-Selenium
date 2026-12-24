from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from time import sleep

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get('https://www.reddit.com/')
driver.maximize_window()
driver.implicitly_wait(20)

right_click = driver.find_element(By.XPATH,'//*[@id="TOPICS"]/faceplate-expandable-section-helper[1]/details/summary/left-nav-topic-tracker/li/div')
actions = ActionChains(driver)
actions.context_click(right_click).perform()

sleep(5)

driver.quit()

