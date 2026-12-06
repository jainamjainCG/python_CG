# def sum_even(n):
#     a=str(n)
#     b=len(a)
#     d=1
#     if d==b:
#         return 0
#     if a[b%2==0]:
#         c=int(a)
#         d+=2
#         return c+ sum_even(n[d])
#     sum_even(d+1)
# print(sum_even(583246))


def sum_even(n, pos=1):
    a = str(n)

    if n == 0:
        return 0

    digit = int(a[-1])

    if pos % 2 == 0:
        return digit + sum_even(n // 10, pos + 1)
    else:
        return sum_even(n // 10, pos + 1)

print(sum_even(583246))