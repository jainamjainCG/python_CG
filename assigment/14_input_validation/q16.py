num1 = float(input("Enter first number: "))

op = ""
while op != "+" and op != "-" and op != "*" and op != "/":
    op = input("Enter an operator (+, -, *, /): ").strip()
    if op != "+" and op != "-" and op != "*" and op != "/":
        print("Invalid operator. Please enter +, -, *, or /.")

valid_num2 = False
while not valid_num2:
    num2 = float(input("Enter second number: "))
    if op == "/" and num2 == 0:
        print("Error: Division by zero is not allowed. Please enter a non-zero divisor.")
    else:
        valid_num2 = True

if op == "+":
    result = num1 + num2
elif op == "-":
    result = num1 - num2
elif op == "*":
    result = num1 * num2
else:
    result = num1 / num2

print(f"Result: {num1} {op} {num2} = {result}")