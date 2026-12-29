
import secrets
import string

# Get user's name
name = input("Enter your name: ")

# Convert name to lowercase
name = name.lower().strip()

# Generate random number
number = secrets.randbelow(9000) + 1000

# Generate random letters
letters = ''.join(
    secrets.choice(string.ascii_lowercase)
    for i in range(3)
)

# Generate username
username = name + letters + str(number)

# Display result
print("\n----- USERNAME GENERATOR -----")
print("Generated Username:", username)
