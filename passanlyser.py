import re

def password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters.")

    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("Add digits.")

    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1
    else:
        feedback.append("Add special characters.")

    if re.search(r'(.)\1\1', password):
        feedback.append("Avoid repeated characters.")

    # Here you could check against a database of common passwords

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, feedback

# Example usage
pwd = input("Enter your password: ")
strength, tips = password_strength(pwd)
print(f"Strength: {strength}")
if tips:
    print("Suggestions:")
    for tip in tips:
        print("-", tip)
