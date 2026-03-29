import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for _ in range(length))
    return password

while True:
    try:
        length = int(input("Enter password length: "))
        print("Generated Password:", generate_password(length))
    except:
        print("Please enter a valid number!")

    again = input("Generate another? (y/n): ").lower()
    if again != 'y':
        break