age = -1

while age < 0 or age > 120:
    age = int(input("Enter your age (0-120): "))
    if age < 0 or age > 120:
        print("Error: Age must be between 0 and 120.")

print("Accepted age:", age)