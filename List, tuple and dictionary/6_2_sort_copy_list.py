# Task 6: Sorting and Copying
numbers = [45, 12, 78, 23, 56, 9]

asc_sorted = sorted(numbers)
desc_sorted = sorted(numbers, reverse=True)
num_copy = numbers.copy()
num_copy.reverse()

print("Ascending:", asc_sorted)
print("Descending:", desc_sorted)
print("Reversed Copy:", num_copy)
