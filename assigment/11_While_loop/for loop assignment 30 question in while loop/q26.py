# i = int(input("enter no. of row: "))
# n=1
# j=i
# while n<=i:
#     print("*")
    
#     while n<=j:
#         print("*",end="")
        
#     print()
#     n+=1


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