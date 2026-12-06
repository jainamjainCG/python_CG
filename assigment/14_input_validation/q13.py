num = 0

while num < 1 or num > 100:
    num = int(input("Enter an integer between 1 and 100: "))
    if num < 1 or num > 100:
        print("Invalid input. Number must be between 1 and 100.")

print("Accepted number:", num)