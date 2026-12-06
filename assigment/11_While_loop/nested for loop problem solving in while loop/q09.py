table = int(input("enter the number of tables: "))
NOMs = 5
t=1
while t<=table:
    n=1
    while n<=NOMs:
        print(n*t,end=" ")
        n+=1
    print()
    t+=1