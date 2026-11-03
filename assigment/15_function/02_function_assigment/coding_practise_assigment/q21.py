def analyze_number(number):
    if number%2==0:
        number1="even"
    else:
        number1="odd"
    count=0
    number2 = str(number)
    for i in number2:
        count+=1
    return number, number1, count

print(analyze_number(9))