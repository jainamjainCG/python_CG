def apply_discount(price, discount=0):
    disc = (price/100)*discount
    final_price=price-disc
    return final_price
print(apply_discount(1000,47))