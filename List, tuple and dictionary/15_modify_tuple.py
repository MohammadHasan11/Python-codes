# Task 15: Modify a Tuple
numbers = (10, 20, 30, 40, 50)

temp_list = list(numbers)
temp_list[2] = 35
numbers = tuple(temp_list)

print("Modified tuple:", numbers)
