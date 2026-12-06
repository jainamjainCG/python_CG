def count(n):
    if n == 0:
        return

    count(n + 1)

# the function does not reach its base case when it called with count(2) because in line 5 count is increasing the base case needs 0 in it 