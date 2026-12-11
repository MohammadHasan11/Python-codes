# Task 2, Problem 7: Simple Calculator
n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ").strip()

if op == '+':
    print("Result:", n1 + n2)
elif op == '-':
    print("Result:", n1 - n2)
elif op == '*':
    print("Result:", n1 * n2)
elif op == '/':
    if n2 == 0:
        print("Error: Division by zero is not allowed.")
    else:
        print("Result:", n1 / n2)
else:
    print("Error: Invalid operator selected.")
