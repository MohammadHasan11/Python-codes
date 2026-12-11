# Task 4, Problem 5
age_str = input("Enter your age as string: ")
income_str = input("Enter your monthly income as string: ")

age = int(age_str)
monthly_income = float(income_str)
annual_income = monthly_income * 12

print("Converted Age:", age, type(age))
print("Annual Income:", annual_income, type(annual_income))
