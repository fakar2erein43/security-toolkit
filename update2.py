p = "security_toolkit.py"
s = open(p).read()

func = '''import hashlib

def hash_file():
    name = input("File name: ")
    try:
        with open(name, "rb") as f:
            print("SHA256:", hashlib.sha256(f.read()).hexdigest())
    except OSError:
        print("Cannot open file")

while True:'''

if "def hash_file" in s:
    print("Already added")
else:
    s = s.replace("while True:", func, 1)
    s = s.replace('print("6. Exit")', 'print("6. File fingerprint")\n    print("7. Exit")')
    s = s.replace("(1-6)", "(1-7)")
    s = s.replace('elif choice == "6":', 'elif choice == "6":\n        hash_file()\n\n    elif choice == "7":')
    open(p, "w").write(s)
    print("Done")
