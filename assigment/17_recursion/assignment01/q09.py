def digit_sum(n):
    if n==n[0]:
        return n
    a=digit_sum(n//10)
    b=