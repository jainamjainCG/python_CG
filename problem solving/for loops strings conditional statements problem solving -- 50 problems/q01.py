string = input("enter a sentense:")
uppercase= 0 
lowercase= 0
digit = 0
spaces= 0
special_character= 0

for i in string:
    if i>="A" and i<="Z":
        uppercase=uppercase+1
    elif i>="a" and i<="z":
        lowercase = lowercase +1
    elif i>="1" and i<="9":
        digit = digit+1
    elif i==" ":
        spaces=spaces+1
    else:
        special_character=special_character+1
print(f"uppercase={uppercase}")
print(f"lowercasse={lowercase}")
print(f"digits={digit}")
print(f"spaces={spaces}")
print(f"special character={special_character}")

if uppercase>lowercase and uppercase>digit and uppercase>special_character and uppercase>spaces:
    print("uppercase letters has the highest count")
elif lowercase>uppercase and lowercase>digit and lowercase>spaces and lowercase>special_character:
    print("lowercase letters has the highest count")
elif digit>uppercase and digit>lowercase and digit>spaces and digit>special_character:
    print("digits has the highest count")
elif spaces>uppercase and spaces>lowercase and spaces>digit and spaces>special_character:
    print("spaces has the highest count")
elif special_character>uppercase and special_character>lowercase and special_character>digit and special_character>spaces:
    print("special character has the highest count")
else:
    print("Tie")