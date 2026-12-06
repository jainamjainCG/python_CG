def first_digit(n):
    if n>=0 and n<=9:
        print(n)
        return
    first_digit(n//10)
first_digit(837)