from password_tools import check_password, generate_password
from link_tools import check_link
from hash_tools import hash_text, hash_file
from network_tools import scan_port

LEVELS = ["Very Weak", "Weak", "Okay", "Good", "Strong"]
PORTS = [21, 22, 80, 443, 3306, 8080]

def menu():
    print("\n=== Security Toolkit ===")
    print("1. Check password strength")
    print("2. Check suspicious link")
    print("3. Hash text")
    print("4. Scan common ports")
    print("5. Generate password")
    print("6. File fingerprint")
    print("7. Exit")

def main():
    while True:
        menu()
        choice = input("Choose an option (1-7): ")

        if choice == "1":
            pw = input("Enter password: ")
            score, tips = check_password(pw)
            print("Strength:", LEVELS[score])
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
            for port in PORTS:
                status = "OPEN" if scan_port(host, port) else "closed"
                print("Port", port, "is", status)

        elif choice == "5":
            try:
                length = int(input("Password length: "))
            except ValueError:
                print("Please enter a number")
                continue
            if length < 8:
                print("Use at least 8 characters")
                continue
            print(generate_password(length))

        elif choice == "6":
            name = input("File name: ")
            try:
                print("SHA256:", hash_file(name))
            except OSError:
                print("Cannot open file")

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
