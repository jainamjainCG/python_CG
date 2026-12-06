fail = 0
passs = 0
good = 0
excellent = 0
for i in range(10):
    marks = int(input("enter the marks :"))
    if marks<35:
        fail=fail+1
    elif marks<50:
        passs=passs+1
    elif marks<75:
        good=good+1
    elif marks<100:
        excellent=excellent+1
    else:
        print("enter the marks again")

print("fail=",fail)
print("passs=",passs)
print("good=",good)
print("excellent=",excellent)