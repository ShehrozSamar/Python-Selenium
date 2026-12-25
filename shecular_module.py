from datetime import datetime
import time
import schedule
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import smtplib
from email.mime.multipart import MIMEMultipart

now = datetime.now()

while True:
    def workingaa():
        try:
            chrome_options = webdriver.ChromeOptions()
            chrome_options.add_argument('--headless')  # Run Chrome in headless mode
            driver = webdriver.Chrome(service=Service(ChromeDriverManager().install(), options=chrome_options))
            driver.get('https://coinmarketcap.com/currencies/dogecoin/')
            driver.maximize_window()
            driver.execute_script("window.open('https://coinmarketcap.com/currencies/bitcoin/','new window')")
            wins = driver.window_handles
            time.sleep(2)
            driver.switch_to.window(wins[0])
            price_element = driver.find_element(By.XPATH,'//*[@id="section-coin-overview"]/div[2]/span')
            now = datetime.now()
            print(f"Time: {now} and Bitcoin price is {price_element.text}")
            driver.switch_to.window(wins[1])
            time.sleep(2)
            price1_element = driver.find_element(By.XPATH, '//*[@id="section-coin-overview"]/div[2]/span')
            print(f"this is doge coin price: {price1_element}")

            with open('new.txt','w') as filess:
                filess.write(price_element.text,price1_element)

            # Close the WebDriver instance after each execution
            driver.quit()

        except Exception as e:
            print(f"Error encountered while checking price: {e}")
    workingaa()

    with open('new.txt','r') as new:
        files = new.readline()

    msg = MIMEMultipart()
    msg['From'] = 'coursesinfo9@gmail.com'
    msg['To'] = 'hamadali7t1@gmail.com'
    msg['Subject'] = (f'Bitcoin price update {now}')
    body = f"""" <html> <i> <b> 'Hi Shahroz', <br> this is bitcoin price : {files} and time is {now} <i></b> </html> """
    msg.attach(MIMEText(body,'html'))

    import os
    my_email = os.environ.get("GMAIL_ADDRESS")  # set via environment variable, never commit
    import os
    password = os.environ.get("GMAIL_APP_PASSWORD")  # set via environment variable, never commit
    connection = smtplib.SMTP('smtp.gmail.com', 587)
    connection.starttls()
    connection.login(user=my_email, password=password)
    connection.send_message(msg)
    connection.quit()
    print(f"email send done at {now}")
    time.sleep(60)
