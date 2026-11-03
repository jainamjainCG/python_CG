def classify_number(number):
        if number>0:
            return "positive"
        elif number<0:
            return "Negative"
        else:
            return "Zero"
print(classify_number(29))