def product(n):
    if n==0:
        return 1
    a = n%10
    return a*product(n//10)
print(product(234))