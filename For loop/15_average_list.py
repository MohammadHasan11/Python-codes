# Problem 15: Calculate average of all numbers in the list using a for loop
numbers = [10, 20, 30, 40, 50]
total = 0

for num in numbers:
    total += num

average = total / len(numbers)
print("Average:", average)
