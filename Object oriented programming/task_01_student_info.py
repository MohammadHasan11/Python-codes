class Student:
    def __init__(self, student_name, student_id, department, cgpa):
        self.student_name = student_name
        self.student_id = student_id
        self.department = department
        self.cgpa = cgpa

    def display_info(self):
        print(f"Name: {self.student_name}, ID: {self.student_id}, Department: {self.department}, CGPA: {self.cgpa}")


s1 = Student("Rafi", "261-115-001", "CSE", 3.85)
s2 = Student("Nadia", "261-115-002", "EEE", 3.92)
s3 = Student("Tanvir", "261-115-003", "BBA", 3.70)

s1.display_info()
s2.display_info()
s3.display_info()
