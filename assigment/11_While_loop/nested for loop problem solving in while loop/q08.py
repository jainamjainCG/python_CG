table = int(input("enter the number of tables: "))
NOMs = 10
t=1
while t<=table:
    n=1
    while n<=NOMs:
        print(f"{t}*{n}={t*n}",end=" ")
        n+=1
    print()
    t+=1

