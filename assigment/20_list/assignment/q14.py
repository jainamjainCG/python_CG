num = [
    [1,2,3],
    [4,5,6]
]
for i in range(len(num)):
    count=0
    for j in range(len(num[0])):
        a = num[i][j]
        count+=a
    print(count)
    print()