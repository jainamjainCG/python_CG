def get_min_max(a,b):
    if a>b:
        return f"samller value ={b} larger value ={a}"
    elif b>a:
        return f"smaller value ={a} larger value ={b}"
    else:
        return f"both {a} and {b} are equal"
print(get_min_max(0,0))