import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service
driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))

with open('20_website.txt','r') as file:
    data = file.readlines()
    for i in data:
        new = i.strip('\n')
        driver.maximize_window()
        driver.get(new)
        a = f"this is website : {i} and this is title : {driver.title} "

        with open('websitedata.txt','a') as website_data:
            website_data.write(a)