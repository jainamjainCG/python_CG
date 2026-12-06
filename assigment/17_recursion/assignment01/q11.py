count = 0
def count_digits(n):
    if n==0:
        
        return 
    count_digits(n//10)
    count+=1
    return count
print(count_digits(5432))