import webbrowser
import time

# File jahan WhatsApp links hain
file_path = r"C:\Users\Shehroz\Desktop\links.txt"

# Read links
with open(file_path, "r", encoding="utf-8") as f:
    links = [line.strip() for line in f if line.strip()]

# Open each link in browser (WhatsApp Web will handle join)
for link in links:
    if "chat.whatsapp.com" in link:
        webbrowser.open(link)
        time.sleep(2)  # thoda delay taki browser overload na ho
