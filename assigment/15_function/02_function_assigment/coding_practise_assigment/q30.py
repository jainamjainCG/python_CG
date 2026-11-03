def order_summary(item, quantity=1, price=100, delivery_fee=40):
    total_cost = (quantity*price)+delivery_fee
    return total_cost
print(order_summary("mind",delivery_fee=30))