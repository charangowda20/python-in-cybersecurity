import secrets

# Generate OTP
otp = str(secrets.randbelow(900000) + 100000)

print("----OTP VERIFICATION SYSTEM----")
print("your OTP is: ",otp)

#Allow 3 attempts

attempts = 3

while attempts > 0:
    user_otp = input("Enter your OTP: ")
    if user_otp == otp:
        print("OTP verified successfully!")
        break
    
    else:
        attempts -= 1
        print("Incorrect OTP!")
        
        if attempts > 0:
            print("Attempts remaining: ",attempts)
            
if attempts ==0:
    print("Verification failed, Try again later.")