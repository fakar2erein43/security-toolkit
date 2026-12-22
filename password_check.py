import re

def check_password(password):
    score = 0
    tips = []

    if len(password) >= 8:
        score += 1
    else:
        tips.append("Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        tips.append("Add an uppercase letter")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        tips.append("Add a number")

    if re.search(r"[!@#$%^&*]", password):
        score += 1
    else:
        tips.append("Add a symbol like ! @ # $")

    return score, tips

password = input("Enter a password to check: ")
score, tips = check_password(password)

levels = ["Very Weak", "Weak", "Okay", "Good", "Strong"]
print("Strength:", levels[score])

if tips:
    print("Tips to improve:")
    for tip in tips:
        print("-", tip)
