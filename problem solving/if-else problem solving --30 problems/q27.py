hour = int(input("enter the hour: "))
minute = int(input("enter the minute: "))
second = int(input("enter the second: "))
if 0<=hour<=23:
    if 0<=minute<=59:
        if 0<=second<=59:
            print(f"time = {hour}:{minute}:{second}")
            print("it's a valid time")
else:
    print("time is invalid")