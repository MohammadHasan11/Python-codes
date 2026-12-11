# Task 2, Problem 2
n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))

print("Sum:", n1 + n2)
print("Difference:", n1 - n2)
print("Product:", n1 * n2)
print("Division:", n1 / n2 if n2 != 0 else "Undefined (division by zero)")
print("Floor Division:", n1 // n2 if n2 != 0 else "Undefined")
print("Remainder:", n1 % n2 if n2 != 0 else "Undefined")
print("Exponentiation:", n1 ** n2)
