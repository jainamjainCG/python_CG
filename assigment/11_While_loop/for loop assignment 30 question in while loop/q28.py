rows = int(input("enter the number of rows: "))
cols = rows
r=0

while r<rows:
    c=0
    while c<=r:
        print("*",end="")
        c+=1
    print()
    r+=1