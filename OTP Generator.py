import random
import time

print("Welcome to Secure Login System")

email = input("Enter your email: ")

# Generate 4-digit OTP correctly
otp = random.randint(1000, 9999)

expiry_time = time.time() + 60   # OTP valid for 60 seconds
attempts = 3

print("\nOTP has been sent to your email.")
print("(Practice mode OTP:", otp, ")")   # For testing only

while attempts > 0:
    user_otp = input("\nEnter OTP: ")

    # Check expiry first
    if time.time() > expiry_time:
        print("OTP Expired. Please request a new OTP.")
        break

    # Check correct OTP
    if user_otp == str(otp):
        print("\nLogin Successful!")
        print("Welcome, you did it!")
        break
    else:
        attempts -= 1
        print("Incorrect OTP!")
        print("Attempts left:", attempts)

# If all attempts finished
if attempts == 0:
    print("\nToo many failed attempts. Access Blocked.")

