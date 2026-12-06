num = 0

while num <= 0:
    num = int(input("Enter a positive integer: "))
    if num <= 0:
        print("Invalid input. Please enter an integer greater than 0.")

print("Accepted number:", num)