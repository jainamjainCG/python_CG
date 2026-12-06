balance = 5000.0
amount = 0.0

while amount <= 0 or amount > balance:
    amount = float(input(f"Available balance: ₹{balance}. Enter withdrawal amount: ₹"))
    if amount <= 0:
        print("Invalid amount. Withdrawal must be greater than zero.")
    elif amount > balance:
        print("Invalid amount. Withdrawal cannot exceed available balance.")

balance -= amount
print(f"Withdrawal successful! Updated balance: ₹{balance}")