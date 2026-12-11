class Employee:
    def __init__(self, emp_id, name, basic_salary, allowance, deduction):
        self.emp_id = emp_id
        self.name = name
        self.basic_salary = basic_salary
        self.allowance = allowance
        self.deduction = deduction

    def gross_salary(self):
        return self.basic_salary + self.allowance

    def net_salary(self):
        return self.gross_salary() - self.deduction

    def display_details(self):
        print("ID:", self.emp_id, "Name:", self.name, "Gross:", self.gross_salary(), "Net:", self.net_salary())


e1 = Employee(1, "Rahim", 30000, 5000, 2000)
e2 = Employee(2, "Karim", 45000, 8000, 3000)
e3 = Employee(3, "Salma", 38000, 6000, 1500)

employees = [e1, e2, e3]

for emp in employees:
    emp.display_details()

highest = employees[0]
for emp in employees:
    if emp.net_salary() > highest.net_salary():
        highest = emp

print("Highest Net Salary:", highest.name, "-", highest.net_salary())
