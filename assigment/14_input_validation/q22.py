num = 0

while num < 1 or num > 10:
    num = int(input("Enter an integer from 1 to 10: "))
    if num < 1 or num > 10:
        print("Invalid input. Please enter a number between 1 and 10.")

print("Accepted value:", num)