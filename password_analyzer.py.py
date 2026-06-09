import re
import random
import string
import hashlib

# Common weak passwords
COMMON_PASSWORDS = {
    "password#765",
    "123456",
    "12345@6789",
    "qwerty",
    "admin_654",
    "welcome",
    "password*123"
}

# Simulated old password database
OLD_PASSWORDS = {
    hashlib.sha256("Admin@123".encode()).hexdigest(),
    hashlib.sha256("Welcome@2025".encode()).hexdigest(),
    hashlib.sha256("Password@123".encode()).hexdigest()
}

def generate_strong_password(length=14):
    characters = (
        string.ascii_uppercase +
        string.ascii_lowercase +
        string.digits +
        "!@#$%^&*"
    )

    return ''.join(random.choice(characters) for _ in range(length))

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def analyze_password(username, password):

    score = 0
    feedback = []

    # Length Check
    if len(password) >= 8:
        score += 15
    else:
        feedback.append("Password should be at least 8 characters long.")

    if len(password) >= 12:
        score += 10

    # Uppercase Check
    if re.search(r"[A-Z]", password):
        score += 15
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase Check
    if re.search(r"[a-z]", password):
        score += 15
    else:
        feedback.append("Add at least one lowercase letter.")

    # Number Check
    if re.search(r"\d", password):
        score += 15
    else:
        feedback.append("Add at least one number.")

    # Special Character Check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 15
    else:
        feedback.append("Add at least one special character.")

    # Common Password Check
    if password.lower() in COMMON_PASSWORDS:
        score -= 25
        feedback.append("Password is too common.")

    # Username Check
    if username.lower() in password.lower():
        score -= 15
        feedback.append("Password should not contain your username.")

    # Repeated Character Check
    if re.search(r"(.)\1{2,}", password):
        score -= 10
        feedback.append("Avoid repeated characters such as aaa or 111.")

    # Password Reuse Check
    if hash_password(password) in OLD_PASSWORDS:
        score -= 20
        feedback.append("Password was used previously.")

    score = max(0, min(score, 100))

    # Strength Classification
    if score < 40:
        strength = "WEAK"
    elif score < 70:
        strength = "MEDIUM"
    elif score < 90:
        strength = "STRONG"
    else:
        strength = "VERY STRONG"

    return score, strength, feedback


# =========================
# MAIN PROGRAM
# =========================

print("=" * 60)
print("        PASSWORD STRENGTH ANALYZER")
print("=" * 60)

username = input("Enter Username : ")
password = input("Enter Password : ")

score, strength, feedback = analyze_password(username, password)

print("\n----- PASSWORD ANALYSIS REPORT -----")
print("Strength :", strength)
print("Score    :", score, "/100")

print("\nSHA-256 Hash:")
print(hash_password(password))

if feedback:
    print("\nRecommendations:")
    for item in feedback:
        print("-", item)
else:
    print("\nExcellent! Your password is highly secure.")

print("\nSuggested Strong Password:")
print(generate_strong_password())

print("\nProgram Executed Successfully.")