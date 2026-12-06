str1 = input("enter a name: ").lower()
c=len(str1)
n=0
a=0
while n<c:
    if str1[n]=="a":
        a=a+1
    n+=1
print("no. of 'a' in string are", a)