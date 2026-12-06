quantity = 0
while quantity <= 0:
    quantity = int(input("Enter product quantity: "))
    if quantity <= 0:
        print("Invalid quantity. Must be a positive integer.")

unit_price = 0.0
while unit_price <= 0:
    unit_price = float(input("Enter unit price: ₹"))
    if unit_price <= 0:
        print("Invalid unit price. Must be greater than zero.")

total_cost = quantity * unit_price
print(f"Total cost: ₹{total_cost}")