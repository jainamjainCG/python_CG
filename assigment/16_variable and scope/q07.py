# clicks = 0
# def click():
#     clicks += 1

clicks = 0
def click():
    global clicks
    clicks += 1
    return clicks
done = click
print(done())
print(done())
print(done())
print(done())
print(done())