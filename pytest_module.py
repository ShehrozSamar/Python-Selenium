import csv

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import time
def mydata_password():
    with open('pytestdata.csv','r') as file:
        reader = file.readlines()
        for i in reader:
            a = (i.split(',')[1])
            new = a.strip('\n')
            print(new)


def mydata_username():
    with open('pytestdata.csv','r') as file:
        reader = file.readlines()
        for i in reader:
            a = (i.split(',')[0])
            new = a.strip('\n')
            print(new)



@pytest.mark.parametrize("username,password",[(mydata_username(),mydata_password())])





def test_driver(username,password):
    global driver
    driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))
    driver.get('https://alnafi.com/auth/sign-in')
    driver.maximize_window()
    driver.implicitly_wait(10)

    driver.find_element(By.NAME, 'email').send_keys(username)
    driver.find_element(By.NAME,'password').send_keys(password)
    driver.close()





