# def vowel(a):
#     b=len(a)
#     if a==a[b-1]:
#         if a in "aeiou":
#             return 1
#         return 0 
#     c=0
#     if a in "aeiou":
#         c+=1
#         return 1+ vowel(a[c])
#     c+=1
#     return vowel(a[c])
# print(vowel("education"))


def vowel(a):
    if a == "":
        return 0

    if a[0] in "aeiou":
        return 1 + vowel(a[1:])

    return vowel(a[1:])

print(vowel("education"))