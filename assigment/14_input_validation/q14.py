marks = -1.0

while marks < 0 or marks > 100:
    marks = float(input("Enter marks (0-100): "))
    if marks < 0 or marks > 100:
        print("Invalid input. Marks must be between 0 and 100.")

if marks >= 75:
    print("Result: Distinction")
elif marks >= 60:
    print("Result: First Class")
elif marks >= 35:
    print("Result: Pass")
else:
    print("Result: Fail")