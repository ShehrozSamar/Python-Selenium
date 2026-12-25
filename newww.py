from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
import time
import os

# -------------------- CONFIGURATION ⚙️ --------------------
# Replace with your actual credentials and path
import os
USERNAME = os.environ.get("INSTAGRAM_USERNAME")  # set via environment variable, never commit # <-- CHANGE THIS
import os
PASSWORD = os.environ.get("INSTAGRAM_PASSWORD")  # set via environment variable, never commit # <-- CHANGE THIS
# NOTE: Ensure this path is correct for your system.
# On Windows, using raw string (r"...") is best for paths.
IMAGE_PATH = os.path.abspath(r"E:\Python\Selenium\post.jpg") # <-- CHANGE THIS
CAPTION = "This is an auto-post from Python! 🚀 #Selenium #Automation"

# -------------------- DRIVER SETUP 💻 --------------------
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")
# Add a User-Agent to mimic a real desktop browser (optional but helpful)
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.127 Safari/537.36")
driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 30) # Wait reduced to 30 seconds for efficiency

# Helper function for clicking next/share buttons
def click_next_or_share(driver, wait, text_fragment):
    """Finds and clicks a button containing the given text fragment."""
    # Using a more robust XPath that looks for a button element with text content
    xpath = f"//button[contains(.,'{text_fragment}')]"
    button = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
    # Use JavaScript click as a fallback/robust method
    driver.execute_script("arguments[0].click();", button)
    time.sleep(2) # A short delay after a major interaction

def handle_popups(driver, wait):
    """Handles both 'Save Info' and 'Notifications' popups sequentially."""
    print("Attempting to close popups...")
    
    # List of buttons to try to click (in order of appearance)
    popup_texts = ["Not Now", "Not Now"] # Instagram often uses the same text for both popups

    for i, text in enumerate(popup_texts):
        # We use a shorter, dedicated wait time for popups to avoid long delays if they don't appear
        popup_wait = WebDriverWait(driver, 5)
        try:
            # Look for the button with the text "Not Now"
            # The second time, we look for 'Not Now' again, which usually corresponds to the Notifications popup
            popup_btn = popup_wait.until(
                EC.element_to_be_clickable((By.XPATH, f"//button[contains(text(),'{text}')]"))
            )
            popup_btn.click()
            print(f"Closed Popup #{i+1} ('{text}').")
            time.sleep(2) # Wait a bit for the next potential popup to load
        
        except (TimeoutException, ElementClickInterceptedException):
            # If the element isn't found or is covered, continue to the next one/main process
            print(f"Popup #{i+1} not found or not clickable within the short wait. Continuing...")
        except Exception as e:
            # Catch any other unexpected error during popup handling
            print(f"An unexpected error occurred during popup handling: {e}")
            break # Exit the loop if a serious error occurs

try:
    print("Starting Instagram automation...")

    # -------------------- 1. LOGIN 🔑 --------------------
    print("Navigating to login page...")
    driver.get("https://www.instagram.com/accounts/login/")
    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(USERNAME)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    
    login_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))
    login_btn.click()
    print("Login credentials sent. Waiting for dashboard...")
    
    # Wait until a known post-login element is present (e.g., the New Post button container)
    # The XPath for the New Post button is often reliable for waiting after login.
    wait.until(EC.presence_of_element_located((By.XPATH, "//div[contains(@aria-label, 'New post') or contains(text(), 'Create')]")))

    # -------------------- 2. CLOSE POPUPS (Save Info/Notifications) ❌ --------------------
    handle_popups(driver, wait)
    time.sleep(2) # Final small pause after popups

    # -------------------- 3. GO TO UPLOAD PAGE (New Post Button) ➕ --------------------
    print("Finding the 'New Post' button...")
    # Find the 'Create' button icon (a common identifier is the icon's container/aria label)
    create_button_xpath = "//div[contains(@aria-label, 'New post') or contains(text(), 'Create')]"
    create_button = wait.until(EC.element_to_be_clickable((By.XPATH, create_button_xpath)))
    create_button.click()
    print("Clicked 'New Post'.")

    # -------------------- 4. SELECT IMAGE 🖼️ --------------------
    print(f"Uploading image from: {IMAGE_PATH}")
    file_input = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[@type='file' and contains(@accept,'image')]")
    ))
    file_input.send_keys(IMAGE_PATH)
    time.sleep(3) # Small pause for the image preview to load

    # -------------------- 5. NEXT BUTTON 1 (Cropping/Filter) ▶️ --------------------
    print("Clicking 'Next' button (1/3)...")
    click_next_or_share(driver, wait, "Next")
    
    # -------------------- 6. NEXT BUTTON 2 (Filters/Edits) ▶️ --------------------
    print("Clicking 'Next' button (2/3)...")
    click_next_or_share(driver, wait, "Next")

    # -------------------- 7. ADD CAPTION ✍️ --------------------
    print(f"Adding caption: '{CAPTION}'")
    caption_area_xpath = "//textarea[contains(@aria-label,'Write a caption')]"
    caption_area = wait.until(EC.presence_of_element_located((By.XPATH, caption_area_xpath)))
    caption_area.clear()
    caption_area.send_keys(CAPTION)
    time.sleep(2)

    # -------------------- 8. SHARE BUTTON (Final Step) 📤 --------------------
    print("Clicking 'Share' button (3/3)...")
    click_next_or_share(driver, wait, "Share")

    # -------------------- 9. CONFIRMATION ✅ --------------------
    print("Waiting for post confirmation...")
    confirmation_message_xpath = "//div[contains(text(),'Your post has been shared')]"
    wait.until(EC.presence_of_element_located((By.XPATH, confirmation_message_xpath)))
    
    print("\n✅ Post uploaded successfully!")

except Exception as e:
    print(f"\n❌ An error occurred: {e.__class__.__name__}: {e}")
    # Save a screenshot to help debug what the screen looked like when it failed
    driver.save_screenshot("error_screenshot.png")
    print("A screenshot 'error_screenshot.png' has been saved for debugging.")

finally:
    print("Closing browser...")
    driver.quit()