class Employee:
    def __init__(self, employee_name, employee_id, salary, designation):
        self.employee_name = employee_name
        self.employee_id = employee_id
        self.salary = salary
        self.designation = designation

    def display_details(self):
        print(f"Name: {self.employee_name}, ID: {self.employee_id}, Designation: {self.designation}, Monthly Salary: {self.salary}")

    def calculate_annual_salary(self):
        return self.salary * 12

    def apply_increment(self, percentage):
        if percentage > 0:
            self.salary += self.salary * (percentage / 100)


emp = Employee("Samiul", "EMP-405", 45000, "Software Engineer")
emp.display_details()
print("Annual Salary:", emp.calculate_annual_salary())
emp.apply_increment(10)
print("Updated Monthly Salary:", emp.salary)
