import secrets
import string

name=input("Enter your name: ").lower().strip()

if not name.isalpha():
    print("Please enter letters only.")
else:
    count = int(input("how many usernames to generator?"))
    
    print("\n----GENERATED USERNAMES----")
    
    for i in range(count):
        letters= ''.join(secrets.choice(string.ascii_lowercase)for _ in range(3))
        number = secrets.randbelow(9000) + 1000
        username = name + letters + str(number)
        print(i+1,".",username)
        