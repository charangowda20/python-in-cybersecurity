# Passowrd Length Validation

password = input("Enter your password: ")

# Calculation password length
length = len(password)

print("\n -------PASSWORD LENGTH REPORT-------")

print("Password Length: ",length)

#Check password length

if length < 8:
    print("Password Status: WEAK")
    print("Password must contain at least 8 character.")
    
elif length < 12:
    print("Password Status: MEDIUM")
    print("Consider using at least 12 characters.")
    
else:
    print("Password Status: GOOD")
    print("Your password meets the length requirements.")