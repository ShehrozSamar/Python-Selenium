from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time

# ---------- CONFIG ----------
import os
username = os.environ.get("INSTAGRAM_USERNAME")  # set via environment variable, never commit
import os
password = os.environ.get("INSTAGRAM_PASSWORD")  # set via environment variable, never commit
image_path = r"E:\Python\Selenium\post.jpg"
caption = "This is an auto-post from Python!"

# ---------- DRIVER SETUP ----------
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
# Uncomment this line to run headless (no GUI, faster)
# options.add_argument("--headless")
driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 30)  # wait timeout 30 seconds
actions = ActionChains(driver)

try:
    print("🚀 Starting Instagram auto-post script...")

    # ---------- LOGIN ----------
    driver.get("https://www.instagram.com/accounts/login/")
    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(username)
    driver.find_element(By.NAME, "password").send_keys(password)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))).click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(@href,'/direct/')]")))
    print("✅ Logged in successfully.")

    # ---------- CLOSE POPUPS ----------
    try:
        save_info_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Save Info')]")))
        save_info_btn.click()
        time.sleep(2)
    except:
        pass

    try:
        not_now_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Not Now')]")))
        not_now_btn.click()
        time.sleep(2)
    except:
        pass
    print("✅ Popups handled.")

    # ---------- UPLOAD PAGE ----------
    driver.get("https://www.instagram.com/create/select/")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))

    # ---------- SELECT IMAGE ----------
    file_input = driver.find_element(By.XPATH, "//input[@type='file']")
    file_input.send_keys(image_path)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Next')]")))
    print("✅ Image selected.")

    # ---------- CLICK FIRST NEXT ----------
    next1 = driver.find_element(By.XPATH, "//button[contains(text(),'Next')]")
    next1.click()
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "textarea")))
    print("✅ Reached caption page.")

    # ---------- ADD CAPTION ----------
    caption_area = driver.find_element(By.TAG_NAME, "textarea")
    caption_area.clear()
    caption_area.send_keys(caption)
    print("✅ Caption added.")
    time.sleep(1)  # Small delay to ensure input registered

    # ---------- CLICK SECOND NEXT TO SHARE SCREEN ----------
    next2 = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Next')]")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", next2)
    driver.execute_script("arguments[0].click();", next2)

    # Wait for share screen to load by URL or presence of Share button
    wait.until(lambda d: "create/details" in d.current_url or EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Share']"))(d))
    print("✅ Reached share screen.")

    # ---------- LOCATE AND CLICK SHARE BUTTON ----------
    # Print all buttons' text for debugging
    all_buttons = driver.find_elements(By.TAG_NAME, "button")
    print("Buttons on share screen:")
    for idx, btn in enumerate(all_buttons, start=1):
        print(f"{idx}: '{btn.text}'")

    # Locate Share button by exact text 'Share'
    share_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Share']")))

    # Scroll to and highlight the Share button
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", share_btn)
    driver.execute_script("arguments[0].style.border='3px solid red';", share_btn)
    time.sleep(1)  # small pause for visual/debugging if watching

    # Click using ActionChains for reliability
    try:
        actions.move_to_element(share_btn).click().perform()
        print("✅ Share button clicked using ActionChains.")
    except Exception as e:
        print(f"⚠️ ActionChains click failed: {e}. Trying JavaScript click...")
        driver.execute_script("arguments[0].click();", share_btn)
        print("✅ Share button clicked using JavaScript.")

    # ---------- POST UPLOAD CONFIRMATION ----------
    print("⏳ Waiting for post upload confirmation...")
    time.sleep(5)
    try:
        wait.until(lambda d: "instagram.com/p/" in d.current_url or d.current_url.endswith("/"))
        print("✅ Post uploaded successfully!")
    except:
        print("⚠️ Unable to confirm the post upload. Please check your profile manually.")

except Exception as e:
    print(f"❌ An error occurred: {e}")
    driver.save_screenshot("error_screenshot.png")
    print("📸 Screenshot saved as 'error_screenshot.png' for inspection.")

finally:
    driver.quit()
    print("🔚 Script finished.")
