count = 0
while count < 1 or count > 20:
    count = int(input("How many numbers do you want to enter (1-20)? "))
    if count < 1 or count > 20:
        print("Invalid count. Please enter an integer from 1 to 20.")

min_val = 0.0
max_val = 100.0
total = 0.0

for i in range(1, count + 1):
    num = min_val - 1.0
    while num < min_val or num > max_val:
        num = float(input(f"Enter number {i} ({min_val} to {max_val}): "))
        if num < min_val or num > max_val:
            print(f"Invalid value. Please enter a number between {min_val} and {max_val}.")
    total += num

average = total / count
print("Average:", average)