class Person:
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}, Address: {self.address}")


class Student(Person):
    def __init__(self, name, age, address, student_id, department):
        super().__init__(name, age, address)
        self.student_id = student_id
        self.department = department

    def display_info(self):
        super().display_info()
        print(f"Student ID: {self.student_id}, Department: {self.department}")


class Teacher(Person):
    def __init__(self, name, age, address, employee_id, subject, salary):
        super().__init__(name, age, address)
        self.employee_id = employee_id
        self.subject = subject
        self.salary = salary

    def display_info(self):
        super().display_info()
        print(f"Employee ID: {self.employee_id}, Subject: {self.subject}, Salary: {self.salary}")


student = Student("Mahmud", 20, "Mirpur, Dhaka", "261-115-014", "CSE")
teacher = Teacher("Dr. Karim", 42, "Dhanmondi, Dhaka", "TCH-102", "Object Oriented Programming", 75000)

student.display_info()
print("---")
teacher.display_info()
