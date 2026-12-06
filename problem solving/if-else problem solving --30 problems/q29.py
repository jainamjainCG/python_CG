num1 = int(input("enter the number1: "))
num2 = int(input("enter the number2: "))
num3 = int(input("enter the number3: "))
if num1>num2 and num1<num3:
    print(f"{num1} is seconnd largest")
elif num2>num1 and num2<num3:
    print(f"{num2} is second largest")
elif num3>num1 and num3<num2:
    print(f"{num3} is second largest")
elif num1>num3 and num1<num2:
    print(f"{num1} is seconnd largest")
elif num2>num3 and num2<num1:
    print(f"{num2} is second largest")
elif num3>num2 and num3<num1:
    print(f"{num3} is second largest")
else:
    print("enter the number again")