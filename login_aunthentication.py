# Login Authentication System

# Store registered user credentials
users = {
    "charan": "Charan@123",
    "admin": "Admin@456",
    "student": "Student@789"
}

print("===== LOGIN AUTHENTICATION SYSTEM =====")

# Get username and password
username = input("Enter username: ")
password = input("Enter password: ")

# Verify login credentials
if username in users and users[username] == password:

    print("\nLogin Successful!")
    print("Welcome,", username)
    print("Access Granted.")

else:

    print("\nLogin Failed!")
    print("Invalid username or password.")
    print("Access Denied.")