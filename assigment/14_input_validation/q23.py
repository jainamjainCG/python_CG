score1 = -1.0
while score1 < 0 or score1 > 100:
    score1 = float(input("Enter score 1 (0-100): "))
    if score1 < 0 or score1 > 100:
        print("Invalid score 1. Must be between 0 and 100.")

score2 = -1.0
while score2 < 0 or score2 > 100:
    score2 = float(input("Enter score 2 (0-100): "))
    if score2 < 0 or score2 > 100:
        print("Invalid score 2. Must be between 0 and 100.")

score3 = -1.0
while score3 < 0 or score3 > 100:
    score3 = float(input("Enter score 3 (0-100): "))
    if score3 < 0 or score3 > 100:
        print("Invalid score 3. Must be between 0 and 100.")

total = score1 + score2 + score3
average = total / 3

print("Total score:", total)
print("Average score:", average)