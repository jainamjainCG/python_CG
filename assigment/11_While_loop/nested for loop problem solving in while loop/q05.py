rows = int(input("enter the number of rows: "))
i=0

while i<rows+1:
    cols=rows-i
    c=0
    while c<cols:
        print("*",end=" ")
        c+=1
    print()
    i+=1