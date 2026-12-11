# Task 30: Remove Duplicate Names
names = ["Rahim", "Karim", "Rahim", "Sakib", "Karim", "Nila"]

names_set = set(names)
unique_names_list = list(names_set)

print("Unique names list:", unique_names_list)

# Explanation:
# Python sets use hash tables to store unique elements. 
# Because hashing relies on hash codes rather than index positions, 
# set conversion does not guarantee preserving the original insertion order.
