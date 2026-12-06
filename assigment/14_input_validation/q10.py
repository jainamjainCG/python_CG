secret_pin = 2468
attempts = 0
pin = 0

while attempts < 3 and pin != secret_pin:
    pin = int(input("Enter PIN: "))
    attempts += 1
    if pin == secret_pin:
        print("Correct PIN! Access granted.")
    else:
        remaining = 3 - attempts
        if remaining > 0:
            print(f"Incorrect PIN. {remaining} attempt(s) remaining.")
        else:
            print("Access denied.")