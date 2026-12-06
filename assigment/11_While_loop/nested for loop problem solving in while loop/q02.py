rows = int(input("enter the number in rows: "))
cols = int(input("enter the number of columns: "))
r=0
while r<rows:
    c=1
    while c<=cols:
        print(c,end=" ")
        c+=1
    print()
    r+=1