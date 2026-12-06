temp = -100.0

while temp < -20 or temp > 45:
    temp = float(input("Enter temperature (-20 to 45): "))
    if temp < -20 or temp > 45:
        print("Invalid temperature. Please enter a value between -20 and 45.")

print("Accepted temperature:", temp)