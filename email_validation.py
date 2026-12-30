import re
 
 # Get email from user
email = input("Enter your address: ")

#define email pattern
pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

# Validation email

if re.match(pattern,email):
    print("\n----EMAIL VALIDATION REPORT----")
    print("Email Address: ",email)
    print("Status: VALID EMAIL")

else:
    print("\n----EMAIL VALIDATION REPORT----")
    print("Email Address: ",email)
    print("Status: INVALID EMAIL")