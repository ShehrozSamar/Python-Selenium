import smtplib
import time
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from email.mime.image import MIMEImage
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from time import *
from datetime import datetime
import schedule
from datetime import timedelta

now = datetime.now()

def email():
    try:
        msg = MIMEMultipart()
        msg['From'] = 'coursesinfo9@gmail.com'
        #msg['To'] = 'ranashahroz832@gmail.com'
        msg['To'] = 'iamok73727@gmail.com'
        msg['Subject'] = ('new update')
        body = ("Hello there, I'm shahroz")




        #attachment
        attachment = open('12.txt','rb')
        part = MIMEBase('application', 'octet-stream')
        part.set_payload((attachment).read())
        encoders.encode_base64(part)
        part.add_header('content-disposition', "attachment; filename=%s" % attachment)
        msg.attach(part)

        msg.attach(MIMEText(body,'text'))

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
    except Exception as e:
        print(f'Something went wrong : {e}')


schedule=schedule.every(1).minutes.do(email())


while True:
    schedule.run_pending()  # Run any pending jobs
    time.sleep(1)  # Sleep for a second