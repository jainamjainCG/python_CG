month = 0
day = 0

while month < 1 or month > 12 or day < 1 or day > 31:
    month = int(input("Enter month number (1-12): "))
    day = int(input("Enter day number (1-31): "))

    if month < 1 or month > 12 or day < 1 or day > 31:
        print("Invalid input. Month must be 1-12 and day must be 1-31.")

print(f"Accepted Month: {month}, Accepted Day: {day}")