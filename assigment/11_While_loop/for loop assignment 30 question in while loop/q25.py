str1 = input("enter a name: ")
c=len(str1)
n=0
a=0
while n<c:
    if str1[n]>="A" and str1[n]<="Z":
        a = a+1
    n+=1
print("number of uppercasse letters are: ",a)