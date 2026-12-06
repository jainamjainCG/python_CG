def  slicing(a):
    if a==a[-1]:
        return 1
    n=0
    if a!=a[-1]:
        n+=1
        return 1 + slicing(a[n])
print(slicing("coding"))