rows = int(input("enter the number of rows: "))
cols = rows
r=1
while r<rows+1:
    c=0
    while c<cols:
        print(r,end=" ")
        c+=1
    print()
    r+=1