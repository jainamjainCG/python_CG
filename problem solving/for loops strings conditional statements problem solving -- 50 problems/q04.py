correct = 0
wrong = 0
for i in range(5):
    password = input("enter the password:")
    if password>7:
        correct=correct+1
    elif password>="A":
        correct=correct+1
    elif password>="a":
        correct=correct+1
    elif password>="0" and password<="9":
        correct=correct+1
    else:
        correct=correct+1

if correct==5:
    print("password is strong")
elif correct>=3:
    print("password is medium")
elif correct<3:
    print("password is weak")
else:
    print("choose a strong password")