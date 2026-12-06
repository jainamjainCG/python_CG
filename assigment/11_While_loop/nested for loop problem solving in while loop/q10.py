num = int(input("enter the number: "))
NOSs = 5
n=1
while n<=num:
    s=1
    while s<=NOSs:
        print(s**2,end=" ")
        s+=1
    print()
    n+=1