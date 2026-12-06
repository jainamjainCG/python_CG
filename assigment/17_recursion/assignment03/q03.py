def sum_of_odd(n):
        if n==1:
            return 1
        if n%2==0:
            return sum_of_odd(n-1)
        elif n%2!=0:
            a=sum_of_odd(n-1)
            return n + a
        
                
print(sum_of_odd(10))