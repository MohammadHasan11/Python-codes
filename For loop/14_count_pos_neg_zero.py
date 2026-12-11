# Problem 14: Count positive, negative, and zero values
numbers = [10, -5, 0, 25, -12, 8, 0, -3, 15]

pos = 0
neg = 0
zeros = 0

for num in numbers:
    if num > 0:
        pos += 1
    elif num < 0:
        neg += 1
    else:
        zeros += 1

print("Positive:", pos)
print("Negative:", neg)
print("Zeros:", zeros)
