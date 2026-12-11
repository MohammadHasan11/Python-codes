# Task 10: Nested List
data = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]

print("Element 20:", data[0][1])
print("Element 50:", data[1][1])
print("Element 90:", data[2][2])
print("Second row:", data[1])

first_column = [row[0] for row in data]
print("First column as list:", first_column)
