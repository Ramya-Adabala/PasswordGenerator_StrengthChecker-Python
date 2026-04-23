import random
import string

def generate_password(length):
    chars = string.ascii_letters + string.digits + "!@#$%"
    return ''.join(random.choice(chars) for _ in range(length))

def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c in "!@#$%" for c in password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score == 3:
        return "Medium"
    else:
        return "Strong"

def main():
    print("1. Generate Password")
    print("2. Check Password Strength")
    
    choice = input("Enter choice (1/2): ")

    if choice == "1":
        length = int(input("Enter password length: "))
        pwd = generate_password(length)
        print("Generated Password:", pwd)
        print("Strength:", check_strength(pwd))

    elif choice == "2":
        user_pwd = input("Enter your password: ")
        print("Strength:", check_strength(user_pwd))

    else:
        print("Invalid choice")

main()