from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Initialize Chrome options
options = webdriver.ChromeOptions()

# Set user data directory to your profile path
options.add_argument(r'--user-data-dir=C:\Users\Shahroz\AppData\Local\Google\Chrome\User Data')

# Set profile directory (ensure this matches your actual profile name)
options.add_argument('--profile-directory=Profile 3')  # Replace 'Profile 3' with your actual profile name

# Start the webdriver using WebDriver Manager
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

# Open YouTube to test if it works
driver.get("http://www.youtube.com")  
print(driver.title)  # Print the title of the page

# Perform any additional actions here, e.g., logging in or navigating

# Close the browser
driver.quit()