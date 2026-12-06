balance = 10000
amount = 0

while amount <= 0 or amount > balance or amount % 100 != 0:
    amount = int(input(f"Current balance: ₹{balance}. Enter withdrawal amount (multiple of ₹100): ₹"))
    if amount <= 0:
        print("Invalid amount. Withdrawal must be positive.")
    elif amount > balance:
        print("Invalid amount. Cannot exceed your available balance.")
    elif amount % 100 != 0:
        print("Invalid denomination. Amount must be a multiple of ₹100.")

balance -= amount
print(f"Withdrawn amount: ₹{amount}")
print(f"Remaining balance: ₹{balance}") 