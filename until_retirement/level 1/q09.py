num = int(input("enter a number"))

if num%4==0:
    if num%100==0 and num%400!=0:
        print("not a leap year")
    else:
        print("it,s a leap year")
else:
    print("it,s not a leap year")
        