# Task 3: Modify a List
fruits = ["Apple", "Banana", "Cherry", "Date", "Elderberry"]

fruits[1] = "Mango"
fruits.append("Orange")
fruits.insert(1, "Pineapple")

if "Apple" in fruits:
    fruits.remove("Apple")

print("Final fruits list:", fruits)
