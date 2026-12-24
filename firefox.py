from selenium import webdriver
from selenium.webdriver.firefox.service import Service

path = Service(r"E:\Python\Selenium\driver\geckodriver.exe")  # Ensure the path is correct
driver = webdriver.Firefox(service=path)

driver.get("https://www.youtube.com/")
