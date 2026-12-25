print("Banking Hamad limited")
print("1.Sendmoney")
print("2.Paybill")
print("3.Pay via Rast")
print("4.Easy paisa")
print("5.Jazz cash ")
print("6.Send to other wallet")

account_balance='5000'
import os
password = os.environ.get("LOGIN_PASSWORD")  # set via environment variable, never commit
choice = input("Please enter any value : ")
if choice == 1:
    a=int(input("Please enter your account number:"))
    b=int(input("Please enter money you want send"))
    c=int(input("Please enter your password:"))
    if b == password:
        print(f"your account number {a} send money successfully)")