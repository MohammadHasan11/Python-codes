# Problem 13: Find the largest number in a list using a for loop
numbers = [12, 45, 7, 89, 34, 67, 23]
largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number:", largest)
