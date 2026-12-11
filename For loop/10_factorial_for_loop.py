# Problem 10: Factorial of a positive integer using a for loop
n = int(input("Enter a positive integer: "))

if n < 0:
    print("Factorial is not defined for negative numbers.")
else:
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    print(f"Factorial of {n} is {fact}")
