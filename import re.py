import re

password = input("enter your password: ")
length = len(password) >= 8
uppercase = re.search(r"[A-Z]",password)
lowercase = re.search(r"[a-z]",password)
digits = re.search(r"[0-9]",password)
special = re.search(r"[^A-Za-z0-9]",password)

score = sum([
    length,
    bool(uppercase),
    bool(lowercase),
    bool(digits),
    bool(special)
])

if score <= 2:
    print("Password Strength : Week")
    
elif score <= 4:
    print("Password Strength : Medium")
    
else :
    print("Password strength : Strong")
    
print("---Password Requrements---")

print("Length:  ", "Yes" if length else "No")
print("Uppercase: ", "Yes" if uppercase else "NO")
print("Lowercase: ", "Yes" if lowercase else "No")
print("Digits: ", "Yes" if digits else "No")
print("Special: ", "Yes" if special else "No")
