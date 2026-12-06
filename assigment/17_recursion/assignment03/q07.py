def digit(n,t):
    a=n%10
    if a==t:
        print("True")
        return
    if n<=9:
        if a==t:
            print("True")
            return
        print("False")
        return
        
    digit(n//10,t)

digit(4826,8)
digit(4826,7)