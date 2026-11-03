def calculate_stats(a,b,c):
    if a>b and a>c:
        print(f"{a} is largest number")
    elif b>a and b>c:
        print(f"{b}is greatest")
    else:
        print(f"{c} is greatest")

    if a<b and a<c:
            print(f"{a} is smallest number")
    elif b<a and b<c:
            print(f"{b} is smallest")
    else:
            print(f"{c} is smallest")

    sum = a+b+c
    return sum
print(calculate_stats(10,7,11))