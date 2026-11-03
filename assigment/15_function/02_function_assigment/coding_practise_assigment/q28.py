def convert_temperature(value, scale="C"):
    if scale=="C":
        print(value)
    elif scale=="F":
        print(value+273)
    else:
        print("error")
convert_temperature(33,scale="C")
convert_temperature(33,scale="F")