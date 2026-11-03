def calculate_pay(hours, rate=200, bonus=0):
    total_salary = hours*rate+bonus
    return total_salary
print(calculate_pay(90,bonus=400,rate=250))