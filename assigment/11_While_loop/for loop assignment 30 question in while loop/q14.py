i = int(input("enter a number i:"))
num=1
numbers_which_are_divisible=0
while num<=i:
    if num%3==0:
        numbers_which_are_divisible+=1
        print(num)
    num+=1
print(f"no. of digit divisible by 3 is {numbers_which_are_divisible}")