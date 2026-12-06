# def digits(i,t):
#     if i==0:
#         count = 1
#         return count
#     b = i%10
#     if t ==b:
#         1 + count
#         c = i//10
#         digits(c)
#         return
# print(digits(52525,5))

def digits(i, t):
    if i == 0:
        return 0

    b = i % 10

    if b == t:
        return 1 + digits(i // 10, t)
    else:
        return digits(i // 10, t)

print(digits(52525, 5))