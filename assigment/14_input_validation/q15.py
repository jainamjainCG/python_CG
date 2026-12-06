is_valid = False

while not is_valid:
    username = input("Enter username: ").strip()
    password = input("Enter password: ")

    is_valid = True

    if len(username) < 5:
        print("Error: Username must contain at least 5 characters after trimming outer spaces.")
        is_valid = False
    if " " in username:
        print("Error: Username must not contain internal spaces.")
        is_valid = False
    if len(password) < 8 or len(password.strip()) == 0:
        print("Error: Password must be at least 8 characters and not blank/only spaces.")
        is_valid = False

    if not is_valid:
        print("Please enter both credentials again.\n")

print("Success! Both username and password are valid.")