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
# options.add_argument("--headless")  # Uncomment if you want no GUI (runs faster)
driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 30)  # Max wait 30 seconds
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

    # ---------- NAVIGATE TO UPLOAD PAGE ----------
    driver.get("https://www.instagram.com/create/select/")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))

    # ---------- UPLOAD IMAGE ----------
    file_input = driver.find_element(By.XPATH, "//input[@type='file']")
    file_input.send_keys(image_path)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Next')]")))
    print("✅ Image selected.")

    # ---------- CLICK FIRST NEXT BUTTON ----------
    next1 = driver.find_element(By.XPATH, "//button[contains(text(),'Next')]")
    next1.click()
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "textarea")))
    print("✅ Reached caption page.")

    # ---------- ADD CAPTION ----------
    caption_area = driver.find_element(By.TAG_NAME, "textarea")
    caption_area.clear()
    caption_area.send_keys(caption)
    print("✅ Caption added.")
    time.sleep(1)  # Small pause to ensure input registers

    # ---------- CLICK SECOND NEXT BUTTON TO REACH SHARE SCREEN ----------
    next2 = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Next')]")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", next2)
    driver.execute_script("arguments[0].click();", next2)

    # Wait until share screen loads (URL or element presence)
    wait.until(lambda d: "create/details" in d.current_url or 
              EC.element_to_be_clickable((By.XPATH, "/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[1]/section/div[1]/div/div/div[3]/button"))(d))
    print("✅ Reached final share screen.")

    # ---------- LOCATE THE SHARE BUTTON USING FULL XPATH ----------
    share_button_xpath = "/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[1]/section/div[1]/div/div/div[3]/button"
    share_btn = wait.until(EC.element_to_be_clickable((By.XPATH, share_button_xpath)))

    # Scroll to the button and highlight it for visibility/debugging
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", share_btn)
    driver.execute_script("arguments[0].style.border='3px solid red';", share_btn)
    time.sleep(1)  # Slight pause

    # Click the Share button: first try ActionChains, fallback to JS click
    try:
        actions.move_to_element(share_btn).click().perform()
        print("✅ Share button clicked using ActionChains.")
    except Exception as e:
        print(f"⚠️ ActionChains click failed ({e}), using JS click fallback.")
        driver.execute_script("arguments[0].click();", share_btn)
        print("✅ Share button clicked using JavaScript.")

    # ---------- WAIT FOR POST UPLOAD CONFIRMATION ----------
    print("⏳ Waiting for post upload confirmation...")
    time.sleep(5)

    # Confirm upload by URL containing '/p/' (post page)
    try:
        wait.until(lambda d: "instagram.com/p/" in d.current_url or d.current_url.endswith("/"))
        print("✅ Post uploaded successfully!")
    except:
        print("⚠️ Could not confirm upload; please verify manually on your Instagram profile.")

except Exception as e:
    print(f"❌ An error occurred: {e}")
    driver.save_screenshot("error_screenshot.png")
    print("📸 Saved screenshot to 'error_screenshot.png' for diagnostics.")

finally:
    driver.quit()
    print("🔚 Script finished.")
