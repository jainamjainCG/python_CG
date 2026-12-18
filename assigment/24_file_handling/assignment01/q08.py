
with open("marks.txt","r",encoding="utf-8") as file:
    marks=(file.read()).split()
    total=0
    for i in marks:
        total+=int(i)
        avg=total/len(marks)
    print("Total:",total)
    print("Avg:",avg)