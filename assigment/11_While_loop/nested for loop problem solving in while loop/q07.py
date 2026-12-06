rows = int(input("enter the number of rows: "))
r=0
while r<=rows:
    c=1
    while c<=r:
        print(r,end=" ")
        c+=1
    print()
    r+=1