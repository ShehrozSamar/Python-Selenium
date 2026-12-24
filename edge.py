from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By

def check_and_print_title(driver, expected_title):
    """Checks the browser's title and prints an appropriate message."""
    webtitle = driver.title
    if webtitle == expected_title:
        print("Yes, this is the title:", webtitle)
    else:
        print("Sorry, that is not the title:", expected_title)

# Improved code with user-friendly error handling:
try:
    driver = webdriver.firefox(service=Service(GeckoDriverManager().install()))
    driver.get("https://secure.internetdownloadmanager.com/buy_idm2.html")
    driver.maximize_window()

    check_and_print_title(driver, "Internet Download Manager Registration")


#except Exception as e:
#    print("An error occurred:", e)
#finally:
#   if driver:  # Close the browser only if it was successfully created
#       driver.quit()
