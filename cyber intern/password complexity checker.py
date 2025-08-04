import re

def check_password_strength(password):
    length_error = len(password) < 8
    lowercase_error = re.search(r"[a-z]", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    digit_error = re.search(r"\d", password) is None
    special_char_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    errors = {
        "Length < 5 characters": length_error,
        "Missing lowercase letter": lowercase_error,
        "Missing uppercase letter": uppercase_error,
        "Missing number": digit_error,
        "Missing special character": special_char_error,
    }

    strength_score = 5 - sum(errors.values())

    print(f"\nPassword Strength: ")
    if strength_score == 5:
        print(" Strong password!")
    else:
        print("Weak password.")

    for error, value in errors.items():
        if value:
            print(f"{error}")

# Example usage
user_password = input("Enter your password: ")
check_password_strength(user_password)
