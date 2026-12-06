balance = 2000.0
deposit = 0.0

while deposit <= 0:
    deposit = float(input("Enter deposit amount: ₹"))
    if deposit <= 0:
        print("Invalid amount. Deposit must be greater than 0.")

balance += deposit
print(f"Deposit successful! New balance: ₹{balance}")