rows = int(input("enter the number of rows: "))
r=1
while r<=rows:
    c=1
    while c<=r:
        d = chr(64+c)
        print(d,end=" ")
        c+=1
    print()
    r+=1