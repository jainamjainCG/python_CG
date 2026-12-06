i = int(input("enter a number i:"))
num=0
sum=0
while num<=i:
    if num%2==0:
        sum=num+sum
    num+=1
print(sum)
