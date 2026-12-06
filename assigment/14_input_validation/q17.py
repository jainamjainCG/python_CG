balance = 10000.0
choice = 0

while choice != 4:
    print("\n--- Banking Menu ---")
    print("1. Check balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Exit")

    choice = int(input("Enter your choice (1-4): "))

    if choice == 1:
        print(f"Current balance: ₹{balance}")

    elif choice == 2:
        deposit = 0.0
        while deposit <= 0:
            deposit = float(input("Enter deposit amount: ₹"))
            if deposit <= 0:
                print("Invalid deposit. Amount must be greater than zero.")
        balance += deposit
        print(f"Deposit successful! Updated balance: ₹{balance}")

    elif choice == 3:
        withdraw = 0.0
        while withdraw <= 0 or withdraw > balance:
            withdraw = float(input("Enter withdrawal amount: ₹"))
            if withdraw <= 0:
                print("Invalid withdrawal. Amount must be greater than zero.")
            elif withdraw > balance:
                print(f"Insufficient balance! Available balance is ₹{balance}.")
        balance -= withdraw
        print(f"Withdrawal successful! Updated balance: ₹{balance}")

    elif choice == 4:
        print("Exiting banking system. Thank you!")

    else:
        print("Invalid menu choice. Please enter 1, 2, 3, or 4.")