from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# ---------- CONFIG ----------
import os
username = os.environ.get("INSTAGRAM_USERNAME")  # set via environment variable, never commit
import os
password = os.environ.get("INSTAGRAM_PASSWORD")  # set via environment variable, never commit
image_path = r"E:\Python\Selenium\post.jpg"
caption = "This is an auto-post from Python!"

# ---------- DRIVER ----------
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 30)

# ---------- LOGIN ----------
driver.get("https://www.instagram.com/accounts/login/")
time.sleep(5)
driver.find_element(By.NAME, "username").send_keys(username)
driver.find_element(By.NAME, "password").send_keys(password)
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(8)

# ---------- CLOSE POPUPS ----------
for xpath in ["//button[contains(text(),'Not Now')]", "//button[contains(text(),'Not Now')]"]:
    try:
        wait.until(EC.element_to_be_clickable((By.XPATH, xpath))).click()
        time.sleep(2)
    except:
        pass

# ---------- UPLOAD PAGE ----------
driver.get("https://www.instagram.com/create/select/")
time.sleep(5)

# ---------- SELECT IMAGE ----------
file_input = wait.until(EC.presence_of_element_located(
    (By.XPATH, "//input[contains(@accept,'image')]")
))
file_input.send_keys(image_path)
time.sleep(5)

# ---------- NEXT BUTTON 1 ----------
next1 = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Next')]")))
next1.click()
time.sleep(3)

# ---------- EDIT/CAPTION PAGE ----------
# Wait until textarea appears
caption_area = wait.until(EC.presence_of_element_located((By.TAG_NAME, "textarea")))
caption_area.clear()
caption_area.send_keys(caption)
time.sleep(2)

# Scroll next button into view and click via JS
next2 = wait.until(EC.presence_of_element_located((By.XPATH, "//button[contains(text(),'Next')]")))
driver.execute_script("arguments[0].scrollIntoView(true);", next2)
driver.execute_script("arguments[0].click();", next2)
time.sleep(3)

# ---------- SHARE POST ----------
share_btn = wait.until(EC.presence_of_element_located((By.XPATH, "//button[contains(text(),'Share')]")))
driver.execute_script("arguments[0].scrollIntoView(true);", share_btn)
driver.execute_script("arguments[0].click();", share_btn)

# Wait to ensure post uploads
time.sleep(10)
driver.quit()
print("✅ Post uploaded successfully!")
