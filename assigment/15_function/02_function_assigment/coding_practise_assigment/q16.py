def format_name(first,last,uppercase=False):
    if uppercase==True:
        return (first+" "+last).upper()
    else:
        return first+" "+last
print(format_name("jainam","jain",True))