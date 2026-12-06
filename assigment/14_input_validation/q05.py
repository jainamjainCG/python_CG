password = ""

while len(password) < 8:
    password = input("Enter a password: ").strip()
    if len(password) < 8:
        print("Invalid password. Must be at least 8 characters (excluding outer spaces).")

print("Success! Password accepted.")