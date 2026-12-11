# Problem 9: Sum of all even numbers between 1 and 100
even_sum = 0
for i in range(1, 101):
    if i % 2 == 0:
        even_sum += i

print("Sum of even numbers (1-100):", even_sum)
