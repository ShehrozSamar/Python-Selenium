from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from time import sleep

try:
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://www.wikipedia.org/")
    driver.implicitly_wait(20)  # Set implicit wait for dynamic elements
    driver.maximize_window()

    # Improved element identification (assuming search bar has ID "searchInput")
    search_box = driver.find_element(By.ID, "searchLanguage")  # Replace with actual ID
    search_box.send_keys("Polski")  # Send Arabic search term

    # Consider explicit wait for search results to avoid unnecessary delays
    # WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "searchResults")))

    sleep(5)  # Adjust sleep time as needed

finally:
    driver.quit()  # Ensure browser closes even on exceptions

