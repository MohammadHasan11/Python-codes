# Task 2, Problem 9: Triangle Validity & Classification
a = float(input("Enter side 1: "))
b = float(input("Enter side 2: "))
c = float(input("Enter side 3: "))

# Triangle Inequality Check
if (a + b > c) and (a + c > b) and (b + c > a):
    print("The side lengths can form a valid triangle.")
    if a == b == c:
        print("Type: Equilateral Triangle")
    elif a == b or b == c or a == c:
        print("Type: Isosceles Triangle")
    else:
        print("Type: Scalene Triangle")
else:
    print("These side lengths cannot form a triangle.")
