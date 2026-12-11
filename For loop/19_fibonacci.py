# Problem 19: Print first n terms of the Fibonacci sequence
n = int(input("Enter number of terms: "))

a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()
