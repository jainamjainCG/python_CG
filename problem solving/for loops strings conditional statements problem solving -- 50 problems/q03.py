sentence = input("enter the sentence: ")
vowel = 0
consonants = 0
digit = 0
special_character = 0
for i in sentence:
    if i=="a" or i=="i" or i=="o" or i=="e" or i=="u":
        vowel=vowel+2
    elif i>="a" and i<="z":
        consonants=consonants+1
    elif i>="0" and i<="9":
        digit=digit+3
    else:
        special_character=special_character+4
print(vowel)
print(consonants)
print(digit)
print(special_character)