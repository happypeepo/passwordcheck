import re

def check_password(password: str) -> bool:

    if len(password) < 8:
        print("Password too short (minimum 8 characters).")
        return False

    if not re.search(r"[A-Z]", password):
        print("Password must contain at least one uppercase letter.")
        return False

    if not re.search(r"[a-z]", password):
        print("Password must contain at least one lowercase letter.")
        return False

    if not re.search(r"\d", password):
        print("Password must contain at least one digit.")
        return False

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        print("Password must contain at least one special character.")
        return False

    if re.search(r"\s", password):
        print("Password must not contain spaces.")
        return False

    print("Password is strong!")
    return True

password = input("Enter a password to check: ")
check_password(password)
