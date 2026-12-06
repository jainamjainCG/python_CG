rows = int(input("enter the number of rows: "))
columns = int(input("enter the number of columns: "))
for i in range(1,rows+1):
    for j in range(1,columns+1):
        print("*",end="")
    print()