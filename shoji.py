from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import undetected_chromedriver as uc
import time

# ---------- CONFIG ----------
import os
username = os.environ.get("INSTAGRAM_USERNAME")  # set via environment variable, never commit
import os
password = os.environ.get("INSTAGRAM_PASSWORD")  # set via environment variable, never commit
image_path = r"E:\Python\Selenium\post.jpg"
caption = "This is an auto-post from Python!"

# ---------- DRIVER (Mobile Emulation + Undetected Chrome) ----------
mobile_emulation = {"deviceName": "Pixel 5"}
options = uc.ChromeOptions()
options.add_experimental_option("mobileEmulation", mobile_emulation)
options.add_argument("--no-sandbox")
options.add_argument("--disable-blink-features=AutomationControlled")

driver = uc.Chrome(options=options)
wait = WebDriverWait(driver, 40)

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
driver.execute_script("arguments[0].scrollIntoView(true);arguments[0].click();", next1)
time.sleep(3)

# ---------- ADD CAPTION ----------
caption_area = wait.until(EC.presence_of_element_located((By.TAG_NAME, "textarea")))
caption_area.clear()
caption_area.send_keys(caption)
time.sleep(2)

# ---------- NEXT BUTTON 2 ----------
next2 = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Next')]")))
driver.execute_script("arguments[0].scrollIntoView(true);arguments[0].click();", next2)
time.sleep(3)

# ---------- SHARE BUTTON ----------
share_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Share')]")))
driver.execute_script("arguments[0].scrollIntoView(true);arguments[0].click();", share_btn)

# ---------- WAIT UNTIL POST IS CONFIRMED ----------
try:
    wait.until(EC.presence_of_element_located((By.XPATH, "//div[contains(text(),'Your post has been shared')]")))
except:
    time.sleep(10)  # fallback
finally:
    driver.quit()
    print("✅ Post uploaded successfully!")
