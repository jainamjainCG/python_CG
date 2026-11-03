def calculate(a,b):
    print("""what operation you wanna do:
    1.addition
    2.subtraction
    3.multiplication
    4.division""")
    opr=int(input("enter the number of operation you wanna do from the list given above:"))
    match opr:
        case 1:
            return a+b
        case 2:
            return a-b
        case 3:
            return a*b
        case 4:
            return a/b
        case _:
            print("invalid input")

print(calculate(5,6))