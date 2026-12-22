import secrets
import string

COMMON_PASSWORDS = {
    "123456", "password", "123456789", "12345678", "12345",
    "qwerty", "abc123", "111111", "123123", "password1",
}

def check_password(pw):
    if pw.lower() in COMMON_PASSWORDS:
        return 0, ["This is one of the most common leaked passwords"]
    score = 0
    tips = []
    if len(pw) >= 8:
        score += 1
    else:
        tips.append("Use at least 8 characters")
    if any(c.isupper() for c in pw) and any(c.islower() for c in pw):
        score += 1
    else:
        tips.append("Mix uppercase and lowercase letters")
    if any(c.isdigit() for c in pw):
        score += 1
    else:
        tips.append("Add at least one number")
    if any(c in "!@#$%^&*" for c in pw):
        score += 1
    else:
        tips.append("Add a special character")
    return score, tips

def generate_password(length):
    chars = string.ascii_letters + string.digits + "!@#$%&*"
    return "".join(secrets.choice(chars) for _ in range(length))
