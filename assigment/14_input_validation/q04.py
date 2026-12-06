choice = 0

while choice < 1 or choice > 4:
    print("\n--- Menu ---")
    print("1. View profile")
    print("2. Edit profile")
    print("3. Settings")
    print("4. Exit")

    choice = int(input("Enter your choice (1-4): "))
    if choice == 1:
        print("Selected option: 1. View profile")
    elif choice == 2:
        print("Selected option: 2. Edit profile")
    elif choice == 3:
        print("Selected option: 3. Settings")
    elif choice == 4:
        print("Selected option: 4. Exit")
    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")