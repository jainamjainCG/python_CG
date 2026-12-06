def even_number(n):
        if n>=2:
            if n%2!=0:
                even_number(n-1)
            elif n%2==0:
                    even_number(n-1)
                    print(n)
                    return
even_number(10)