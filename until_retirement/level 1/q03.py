a = int(input("enter 1st number: "))
b = int(input("enter 2nd number: "))
c = int(input("enter 3rd number: "))

if a>b and a>c:
    print(a)
elif b>c and b>a:
    print(b)
elif c>b and c>a:
    print(c)
elif a==b==c:
    print("All values are equal")
else:
    print("enter the number again")