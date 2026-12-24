from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from time import sleep

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.typerush.com/account.html?play=1")
driver.maximize_window()
driver.implicitly_wait(20)

# Open Rediff in a new window with a name
driver.execute_script("window.open('https://www.rediff.com', 'new_rediff_window')")


#new window open
driver.execute_script("window.open('https://alnafi.com/,' new_alnafi_window')")

# Get window handles (list of identifiers for all open window)
window_handles = driver.window_handles

# Switch to the first window (assuming Typerush)
driver.switch_to.window(window_handles[0])
check = driver.find_elements(By.TAG_NAME,'a')
for i in check:
    print("##############################################")
    print(f"this is website  {i.text} and this is link {i.get_attribute('href')}")
    print("###############################################")
# Switch to the second window (Rediff)
driver.switch_to.window(window_handles[1])
check1 = driver.find_elements(By.TAG_NAME,'a')
for i in check1:

    print(f"this is website  {i.text} and this is link {i.get_attribute('href')}")
    print("###############################################")
sleep(3)  # Wait for 3 seconds (optional)

driver.switch_to.window(window_handles[2])
check2 = driver.find_element(By.TAG_NAME,'a')
for i in check2:
    print(f"this is website name {i.text} and this is link {i.get_attribute('href')}")
    print("###############################################")
driver.quit()

