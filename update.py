p = "security_toolkit.py"
s = open(p).read()

func = '''import secrets, string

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

while True:'''

if "def make_password" in s:
    print("Already added")
else:
    s = s.replace("while True:", func, 1)
    s = s.replace('print("5. Exit")', 'print("5. Generate password")\n    print("6. Exit")')
    s = s.replace("(1-5)", "(1-6)")
    s = s.replace('elif choice == "5":', 'elif choice == "5":\n        make_password()\n\n    elif choice == "6":')
    open(p, "w").write(s)
    print("Done")
