
import secrets
import string

# Get password length from user
length = int(input("Enter password length: "))

# Define character sets
uppercase = string.ascii_uppercase
lowercase = string.ascii_lowercase
digits = string.digits
special = string.punctuation

# Combine all characters
all_characters = uppercase + lowercase + digits + special

# Generate random password
password = ""

for i in range(length):
    password += secrets.choice(all_characters)

# Display password
print("\n----- PASSWORD GENERATOR -----")
print("Generated Password:", password)
print("Password Length:", len(password))
