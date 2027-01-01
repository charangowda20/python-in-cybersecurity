# Login System with Attempt Limiter

users = {
    "charan": "Charan@123",
    "admin": "Admin@456"
}

attempts = 3

print("===== SECURE LOGIN SYSTEM =====")

while attempts > 0:

    username = input("\nEnter username: ")
    password = input("Enter password: ")

    if username in users and users[username] == password:

        print("\nLogin Successful!")
        print("Welcome,", username)
        break

    else:

        attempts -= 1

        print("\nInvalid username or password.")

        if attempts > 0:
            print("Attempts remaining:", attempts)

        else:
            print("Account temporarily locked!")
            print("Access Denied.")