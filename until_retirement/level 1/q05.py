a = int(input("enter 1st number: "))

if a>0 and a<=12:
    print("child")
elif a>13 and a<19:
    print("teenager")
elif a>19:
    print("adult")
else:
    print("enter the age again")