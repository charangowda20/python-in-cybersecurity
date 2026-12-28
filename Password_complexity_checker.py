
import re

# Get password from user
password = input("Enter your password: ")

# Check password conditions
length = len(password) >= 8
uppercase = bool(re.search(r"[A-Z]", password))
lowercase = bool(re.search(r"[a-z]", password))
digit = bool(re.search(r"[0-9]", password))
special = bool(re.search(r"[^A-Za-z0-9]", password))

# Calculate complexity score
score = sum([
    length,
    uppercase,
    lowercase,
    digit,
    special
])

# Display results
print("\n----- PASSWORD COMPLEXITY REPORT -----")

print("Minimum 8 characters:", length)
print("Uppercase letter:", uppercase)
print("Lowercase letter:", lowercase)
print("Number:", digit)
print("Special character:", special)

print("\nComplexity Score:", score, "/ 5")

# Determine complexity
if score <= 2:
    print("Password Complexity: WEAK")

elif score <= 4:
    print("Password Complexity: MEDIUM")

else:
    print("Password Complexity: STRONG")
