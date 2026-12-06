rows = int(input("enter the number of rows: "))
cols = int(input("enter the number of columns: "))
r=0
while r<rows:
    c=0
    while c<cols:
        print("*",end="")
        c+=1
    print()
    r+=1