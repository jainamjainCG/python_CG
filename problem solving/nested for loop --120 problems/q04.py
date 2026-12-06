rows = int(input("enter the number of rows: "))
columns = int(input("enter the number of columns: "))
for i in range(rows):
    for j in range(columns):
        print(f"{i,j}",end="")
    print()