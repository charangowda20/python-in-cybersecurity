
import re

# Get phone number from user
phone = input("Enter your mobile number: ")

# Define Indian mobile number pattern
pattern = r"^[6-9][0-9]{9}$"

# Validate phone number
if re.fullmatch(pattern, phone):

    print("\n----- PHONE NUMBER VALIDATION -----")
    print("Mobile Number:", phone)
    print("Status: VALID NUMBER")

else:

    print("\n----- PHONE NUMBER VALIDATION -----")
    print("Mobile Number:", phone)
    print("Status: INVALID NUMBER")
    print("Enter a valid 10-digit Indian mobile number.")
