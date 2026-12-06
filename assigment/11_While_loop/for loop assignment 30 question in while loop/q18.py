i = int(input("enter a number:"))
num=0
sum=0
while num<=i:
    if num%2==1:
        sum+=num
    num+=1
print(sum)