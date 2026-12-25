from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

# Input links file
input_file = r"C:\Users\Shehroz\Desktop\links.txt"
# Output files
working_file = r"C:\Users\Shehroz\Desktop\working_links.txt"
invalid_file = r"C:\Users\Shehroz\Desktop\invalid_links.txt"

# Read all links from file
with open(input_file, "r", encoding="utf-8") as f:
    links = [line.strip() for line in f if line.strip()]

# Setup Chrome WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

working_links = []
invalid_links = []

for link in links:
    try:
        driver.get(link)
        time.sleep(4)  # wait for page to load

        try:
            # Check if "Join group" button exists
            driver.find_element(By.XPATH, "//div[text()='Join group'] | //span[text()='Join group']")
            print(f"✅ Working: {link}")
            working_links.append(link)
        except:
            print(f"❌ Invalid/Expired: {link}")
            invalid_links.append(link)

    except Exception as e:
        print(f"⚠️ Error checking {link}: {e}")
        invalid_links.append(link)

driver.quit()

# Save results
with open(working_file, "w", encoding="utf-8") as f:
    f.write("\n".join(working_links))

with open(invalid_file, "w", encoding="utf-8") as f:
    f.write("\n".join(invalid_links))

print("\n--- DONE ---")
print(f"Working links saved in: {working_file}")
print(f"Invalid links saved in: {invalid_file}")
