name1 ,age1 = input("enter the name1: "),int(input("enter the age1: "))
name2 ,age2 = input("enter the name2: "),int(input("enter the age2: "))
name3 ,age3 = input("enter the name3: "),int(input("enter the age3: "))
if age1<age2 and age1<age3:
    print(f"{name1} is youngest")
elif age2<age1 and age2<age3:
    print(f"{name2} is youngest")
elif age3<age1 and age3<age2:
    print(f"{name3} is youngest")
elif age1==age2 and age1<age3:
    print(f"{name1} and {name2} both are youngest")
elif age1==age3 and age1<age2:
    print(f"{name1} and {name3} both are youngest")
elif age3==age2 and age2<age1:
    print(f"{name2} and {name3} both are youngest")
else:
    print("all three have same age")