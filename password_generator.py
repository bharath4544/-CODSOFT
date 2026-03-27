# ============================================================
# TASK 3 - PASSWORD GENERATOR
# CodSoft Python Programming Internship
# ============================================================

import random
import string

def generate_password(length, use_uppercase, use_digits, use_symbols):
    characters = string.ascii_lowercase  # always include lowercase

    if use_uppercase:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if not characters:
        return None

    # Guarantee at least one character from each selected category
    password = []
    if use_uppercase:
        password.append(random.choice(string.ascii_uppercase))
    if use_digits:
        password.append(random.choice(string.digits))
    if use_symbols:
        password.append(random.choice(string.punctuation))

    # Fill the rest randomly
    remaining = length - len(password)
    password += random.choices(characters, k=remaining)

    # Shuffle so guaranteed characters aren't always at the start
    random.shuffle(password)
    return "".join(password)

def get_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ["y", "yes"]:
            return True
        elif answer in ["n", "no"]:
            return False
        else:
            print("Please enter 'y' or 'n'.")

def get_length():
    while True:
        try:
            length = int(input("Enter desired password length (8-64): "))
            if 8 <= length <= 64:
                return length
            else:
                print("Please enter a length between 8 and 64.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def password_generator():
    print("=" * 45)
    print("         PASSWORD GENERATOR")
    print("=" * 45)

    while True:
        print("\nConfigure your password:")
        print("-" * 45)

        length = get_length()
        use_uppercase = get_yes_no("Include uppercase letters? (y/n): ")
        use_digits    = get_yes_no("Include numbers? (y/n): ")
        use_symbols   = get_yes_no("Include symbols? (y/n): ")

        password = generate_password(length, use_uppercase, use_digits, use_symbols)

        print("\n" + "=" * 45)
        print(f"  Generated Password: {password}")
        print("=" * 45)

        # Strength indicator
        strength = sum([use_uppercase, use_digits, use_symbols])
        if length >= 16 and strength == 3:
            label = "STRONG"
        elif length >= 12 and strength >= 2:
            label = "MEDIUM"
        else:
            label = "WEAK"
        print(f"  Password Strength : {label}")
        print("=" * 45)

        again = get_yes_no("\nGenerate another password? (y/n): ")
        if not again:
            print("\nStay safe online! Goodbye.")
            break

if __name__ == "__main__":
    password_generator()
