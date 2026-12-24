from selenium import webdriver
from selenium.webdriver.edge.service import Service
from time import sleep

path=Service(r"E:\Python\Selenium\driver\msedgedriver.exe")
driver=webdriver.Edge(service=path)
driver.get("https://www.youtube.com/?app")
driver.maximize_window()
sleep(10)


from selenium import webdriver
from selenium.webdriver.edge.service import Service
from time import sleep

path=Service(r"E:\Python\Selenium\driver\msedgedriver.exe")
driver=webdriver.Edge(service=path)
driver.get("https://www.youtube.com/?app")
driver.maximize_window()
sleep(10)