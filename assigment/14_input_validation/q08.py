username = ""

while len(username) < 5 or " " in username:
    username = input("Enter a username: ").strip()
    if len(username) == 0:
        print("Invalid username. Username cannot be empty.")
    elif len(username) < 5:
        print("Invalid username. Must contain at least 5 characters.")
    elif " " in username:
        print("Invalid username. Cannot contain spaces inside the username.")

print("Accepted username:", username)