
with open("notes.txt","r",encoding="utf-8") as file:
    count=0
    for i in file.readlines():
        count+=1
    print(count)