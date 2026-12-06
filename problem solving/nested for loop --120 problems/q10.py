num = int(input("enter a number: "))
for i in range(1,num+1):
    for j in range(1,num+1):
        if j%2==0:
            print(1,end="")
        elif j%2!=0:
            print(0,end="")
        
    print()