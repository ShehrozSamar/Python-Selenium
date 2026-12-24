import time
import random
import pandas as pd
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Temporary email service API (for example)
temp_mail_url = "https://temp-mail.org/en/"
facebook_url = "https://www.facebook.com/r.php"

# Set up the web driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Step 1: Get a temporary email
driver.get(temp_mail_url)

# Wait for the temporary email to load and extract it
WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'mail')))
temp_email = driver.find_element(By.ID, 'mail').get_attribute('value')

# Step 2: Create a Facebook account
driver.get(facebook_url)
WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.NAME, 'firstname')))

# Fill the form
password = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz0123456789', k=10))
driver.find_element(By.NAME, 'firstname').send_keys('Test')
driver.find_element(By.NAME, 'lastname').send_keys('User')
driver.find_element(By.NAME, 'reg_email__').send_keys(temp_email)
driver.find_element(By.NAME, 'reg_passwd__').send_keys(password)

# Submit the form
driver.find_element(By.NAME, 'websubmit').click()

# Wait for the account creation to complete
time.sleep(10)

# Step 3: Save the email and password in an Excel file
df = pd.DataFrame({'Email': [temp_email], 'Password': [password]})
df.to_excel('facebook_accounts.xlsx', index=False)

# Close the browser
driver.quit()
