
with open("story.txt","r",encoding="utf-8") as file:
    text= file.read()
    words= text.split()
    print(len(words))