def reverse(n):
    if n>=0 and n<=9:
        print(n)
        return 
    a = n%10
    print(a,end="")
    reverse(n//10)
reverse(4827)