def message(n):
    if n==0:
        return
    message(n-1)
    print("hello")
message(3)