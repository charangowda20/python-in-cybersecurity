import re
password = input("Enter your password: ")

# using regular expressions
length = len(password) >=8
uppercase = re.search(r"[A-Z]",password)
lowercase = re.search(r"[a-z]",password)
digits = re.search(r"[0-9]",password)
special = re.search(r"[^A-Za-z0-9]",password)

# score counting
score = sum([
    length,
    bool(uppercase),
    bool(lowercase),
    bool(digits),
    bool(special)
])

# printing password strength
print("\n-----Password strength report-----")
if score <= 2:
    print("Password strength: Week")
elif score <= 4:
    print("Password strength: Medium")
else:
    print("Password strength: Strong")
    
    
print("\nPassword requirements")
print("Length: ", "Yes" if length else "No")
print("Uppercase: ", "Yes" if uppercase else "No")
print("Lowercase: ", "Yes" if lowercase else "No")
print("Digits: ", "Yes" if digits else "No")
print("Special character: ", "Yes" if special else "No")