num = 0

while num <= 0 or num % 3 != 0 or num % 5 != 0:
    num = int(input("Enter a positive integer divisible by both 3 and 5: "))
    if num <= 0 or num % 3 != 0 or num % 5 != 0:
        print("Invalid input. Number must be positive and divisible by both 3 and 5.")

print("Accepted number:", num)