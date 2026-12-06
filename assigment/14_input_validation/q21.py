is_valid = False

while not is_valid:
    password = input("Enter a password: ")

    has_upper = False
    has_lower = False
    has_digit = False
    has_space = False

    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char.isspace():
            has_space = True

    is_valid = True

    if len(password) < 8:
        print("- Rule failed: Password must be at least 8 characters long.")
        is_valid = False
    if not has_upper:
        print("- Rule failed: Must contain at least one uppercase letter.")
        is_valid = False
    if not has_lower:
        print("- Rule failed: Must contain at least one lowercase letter.")
        is_valid = False
    if not has_digit:
        print("- Rule failed: Must contain at least one digit.")
        is_valid = False
    if has_space:
        print("- Rule failed: Must not contain any whitespace characters.")
        is_valid = False

    if not is_valid:
        print("Please try again.\n")

print("Password accepted! All rules satisfied.")