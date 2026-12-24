import pywhatkit
from datetime import datetime, timedelta
import time

# Read numbers from file
with open('shahroz.txt', 'r') as file:
    numbers = file.readlines()
    # Remove newline characters from the end of each line and any leading/trailing whitespaces
    numbers = [number.strip() for number in numbers]
message = "Aslam o alaikum"
send_time = datetime.now() + timedelta(minutes=1)  # Set initial send time to 1 minute from now
for number in numbers:
    pywhatkit.sendwhatmsg(number, message, send_time.hour, send_time.minute)
    print(f"Message sent to {number} at {send_time.strftime('%H:%M')}")
    time.sleep(5)  # Introduce a delay between sending messages
    send_time += timedelta(minutes=1)  # Increment send time by 2 minutes for next message


