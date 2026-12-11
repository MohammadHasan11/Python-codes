class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width

    def calculate_perimeter(self):
        return 2 * (self.length + self.width)

    def display_details(self):
        print(f"Length: {self.length}, Width: {self.width}, Area: {self.calculate_area()}, Perimeter: {self.calculate_perimeter()}")


r1 = Rectangle(10, 5)
r2 = Rectangle(7.5, 4)

r1.display_details()
r2.display_details()
