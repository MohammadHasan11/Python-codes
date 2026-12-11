# Task 18: Tuple Conversion
num_list = [10, 20, 30, 40, 50]
print("Initial type:", type(num_list))

num_tuple = tuple(num_list)
print("Type after converting to tuple:", type(num_tuple))

back_to_list = list(num_tuple)
print("Type after converting back to list:", type(back_to_list))
