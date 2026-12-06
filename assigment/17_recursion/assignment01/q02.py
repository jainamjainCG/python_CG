def total(n):
    if n == 0:
        return 0

    return n + total(n - 1)

#the line 2 and 3 is base case of this function because it tells the function when to stop