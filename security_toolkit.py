import re
import hashlib
import socket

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

def check_link(url):
    warnings = []
    if not url.startswith("https://"):
        warnings.append("Link does not use HTTPS")
    for word in ["login", "verify", "update", "secure", "account", "banking"]:
        if word in url.lower():
            warnings.append("Contains suspicious word: " + word)
    if re.search(r"\d+\.\d+\.\d+\.\d+", url):
        warnings.append("Uses a raw IP address")
    return warnings

def hash_text(text):
    md5 = hashlib.md5(text.encode()).hexdigest()
    sha256 = hashlib.sha256(text.encode()).hexdigest()
    return md5, sha256

def scan_port(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex((host, port))
    sock.close()
    return result == 0

import secrets, string

def make_password():
    try:
        length = int(input("Password length: "))
    except ValueError:
        print("Please enter a number")
        return
    if length < 8:
        print("Use at least 8 characters")
        return
    chars = string.ascii_letters + string.digits + "!@#$%&*"
    print("".join(secrets.choice(chars) for _ in range(length)))

import hashlib

def hash_file():
    name = input("File name: ")
    try:
        with open(name, "rb") as f:
            print("SHA256:", hashlib.sha256(f.read()).hexdigest())
    except OSError:
        print("Cannot open file")

while True:
    print("\n=== Security Toolkit ===")
    print("1. Check password strength")
    print("2. Check suspicious link")
    print("3. Hash text")
    print("4. Scan common ports")
    print("5. Generate password")
    print("6. File fingerprint")
    print("7. Exit")

    choice = input("Choose an option (1-7): ")

    if choice == "1":
        pw = input("Enter password: ")
        score, tips = check_password(pw)
        levels = ["Very Weak", "Weak", "Okay", "Good", "Strong"]
        print("Strength:", levels[score])
        for t in tips:
            print("-", t)

    elif choice == "2":
        url = input("Enter link: ")
        warnings = check_link(url)
        if warnings:
            print("Suspicious! Warnings:")
            for w in warnings:
                print("-", w)
        else:
            print("No obvious red flags found.")

    elif choice == "3":
        text = input("Enter text to hash: ")
        md5_result, sha256_result = hash_text(text)
        print("MD5:   ", md5_result)
        print("SHA256:", sha256_result)

    elif choice == "4":
        host = input("Enter host (e.g. localhost): ")
        for port in [21, 22, 80, 443, 3306, 8080]:
            status = "OPEN" if scan_port(host, port) else "closed"
            print("Port", port, "is", status)

    elif choice == "5":
        make_password()

    elif choice == "6":
        hash_file()

    elif choice == "7":
        print("Goodbye!")
        break

    else:
        print("Invalid choice, try again.")
