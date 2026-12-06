i = int(input("enter a number i:"))
num=1
even=0
while num<=i:
    if num%2==0:
        even+=1
    num+=1
print(f"even numbers = {even}")