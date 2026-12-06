num = 0

while num < 10 or num > 50:
    num = int(input("Enter an integer between 10 and 50: "))
    if num < 10 or num > 50:
        print("Invalid input. Please enter an integer from 10 to 50.")

if num % 2 == 0:
    print(f"{num} is Even.")
else:
    print(f"{num} is Odd.")