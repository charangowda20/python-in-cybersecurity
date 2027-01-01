import re
def validation_phone(phone):
    
    pattern = r"^[6-9][0-9]{9}$"
    if re.fullmatch(pattern, phone):
        return True
    return False    

print("Enter your phone number: ")
phone = input("Enter your phone number: ").strip()
if validation_phone(phone):
    print("\n----PHONE NUMBER VALIDATION REPORT----")
    print("Phone Number: ", phone)
    print("Status: VALID PHONE NUMBER")
else:
    print("\n----PHONE NUMBER VALIDATION REPORT----")
    print("Phone Number: ", phone)
    print("Status: INVALID PHONE NUMBER")