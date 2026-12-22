import random
import string

def generate_password(length=12):
    letters_upper = string.ascii_uppercase
    letters_lower = string.ascii_lowercase
    numbers = string.digits
    symbols = "!@#$%^&*"

    all_chars = letters_upper + letters_lower + numbers + symbols

    password = [
        random.choice(letters_upper),
        random.choice(letters_lower),
        random.choice(numbers),
        random.choice(symbols)
    ]

    for i in range(length - 4):
        password.append(random.choice(all_chars))

    random.shuffle(password)
    return "".join(password)

length = int(input("How long do you want the password? (e.g. 12): "))
how_many = int(input("How many passwords do you want to generate? "))

print("\nGenerated passwords:")
for i in range(how_many):
    print(generate_password(length))
