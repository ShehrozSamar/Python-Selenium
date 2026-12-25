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

# ---------- DRIVER ----------
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
# Uncomment for headless if needed
# options.add_argument("--headless")
driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 60)  # Increased timeout for slower loads
actions = ActionChains(driver)

try:
    print("🚀 Starting Instagram auto-post script...")

    # ---------- LOGIN ----------
    print("📝 Logging in...")
    driver.get("https://www.instagram.com/accounts/login/")
    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(username)
    driver.find_element(By.NAME, "password").send_keys(password)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))).click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(@href,'/direct/')]")))
    print("✅ Logged in successfully.")

    # ---------- CLOSE POPUPS ----------
    print("🔔 Handling popups...")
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
    print("📤 Navigating to upload page...")
    driver.get("https://www.instagram.com/create/select/")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))

    # ---------- SELECT IMAGE ----------
    print("🖼️ Selecting image...")
    file_input = driver.find_element(By.XPATH, "//input[@type='file']")
    file_input.send_keys(image_path)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Next')]")))
    print("✅ Image selected.")

    # ---------- NEXT BUTTON 1 ----------
    print("➡️ Clicking first Next...")
    next1 = driver.find_element(By.XPATH, "//button[contains(text(),'Next')]")
    next1.click()
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "textarea")))
    print("✅ Reached edit/caption page.")

    # ---------- EDIT/CAPTION PAGE ----------
    print("✏️ Adding caption...")
    caption_area = driver.find_element(By.TAG_NAME, "textarea")
    caption_area.clear()
    caption_area.send_keys(caption)
    time.sleep(2)
    print("✅ Caption added.")

    # ---------- NEXT BUTTON 2 ----------
    print("➡️ Clicking second Next to share screen...")
    next2 = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Next')]")))
    driver.execute_script("arguments[0].scrollIntoView(true);", next2)
    driver.execute_script("arguments[0].click();", next2)
    # Wait for share screen: URL should contain 'create/details' or Share button appears
    wait.until(lambda driver: "create/details" in driver.current_url or EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Share') or contains(text(),'Post')]"))(driver))
    print("✅ Reached share screen.")

    # ---------- SHARE POST ----------
    print("🔄 Attempting to find and click Share button...")
    share_btn = None

    # Try multiple selectors for the Share button
    selectors = [
        "//button[contains(text(),'Share')]",
        "//button[contains(text(),'Post')]",
        "//button[@aria-label='Share']",
        "//button[@aria-label='Post']",
        "//button[@data-testid='post-button']",  # Hypothetical, check if exists
        "//div[@role='button' and contains(text(),'Share')]",  # If it's a div
        "//div[@role='button' and contains(text(),'Post')]"
    ]

    for selector in selectors:
        try:
            share_btn = wait.until(EC.element_to_be_clickable((By.XPATH, selector)))
            print(f"✅ Found Share button with selector: {selector}")
            break
        except:
            continue

    if not share_btn:
        # Fallback: Loop through all buttons and find by text
        buttons = driver.find_elements(By.TAG_NAME, "button")
        for btn in buttons:
            if "share" in btn.text.lower() or "post" in btn.text.lower():
                share_btn = btn
                print("✅ Found Share button via fallback loop.")
                break

    if not share_btn:
        raise Exception("Share button not found. Please inspect the page manually (F12 > Elements) and check the button's attributes.")

    # Scroll into view
    driver.execute_script("arguments[0].scrollIntoView(true);", share_btn)
    time.sleep(2)  # Extra wait

    # Try clicking with ActionChains first (moves mouse and clicks)
    try:
        actions.move_to_element(share_btn).click().perform()
        print("✅ Clicked Share button using ActionChains.")
    except:
        # Fallback to JS click
        driver.execute_script("arguments[0].click();", share_btn)
        print("✅ Clicked Share button using JS.")

    # ---------- CONFIRMATION ----------
    print("⏳ Waiting for post to upload...")
    time.sleep(5)
    try:
        wait.until(lambda driver: "instagram.com/p/" in driver.current_url or driver.current_url.endswith("/"))
        print("✅ Post uploaded successfully!")
    except:
        print("⚠️ Post may have uploaded, but confirmation failed. Check your Instagram profile manually.")

except Exception as e:
    print(f"❌ Error occurred: {e}")
    # Save screenshot for debugging
    driver.save_screenshot("error_screenshot.png")
    print("📸 Screenshot saved as 'error_screenshot.png'. Open it to see the page state.")
    print("🔍 Tip: Inspect the screenshot or the page (F12) to find the Share button's exact XPath/text.")

finally:
    driver.quit()
    print("🔚 Script finished.")
