
# Login Attempt Limiter

correct_username = "admin"
correct_password = "admin123"

max_attempts = 3
attempts = 0

while attempts < max_attempts:

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == correct_username and password == correct_password:

        print("Login successful!")
        break

    else:

        attempts += 1

        remaining = max_attempts - attempts

        print("Invalid username or password!")

        if remaining > 0:
            print("Attempts remaining:", remaining)

        else:
            print("Account locked!")
            print("Too many failed login attempts.")
