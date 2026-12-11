name = input("Enter employee name: ")
present = 0
absent = 0

for day in range(1, 8):
    status = input(f"Day {day} (P/A): ").upper()
    while status != "P" and status != "A":
        status = input("Invalid input. Enter P or A: ").upper()
    if status == "P":
        present = present + 1
    else:
        absent = absent + 1

percentage = (present / 7) * 100

print("Employee Name:", name)
print("Present Days:", present)
print("Absent Days:", absent)
print("Attendance Percentage:", round(percentage, 2), "%")

if percentage >= 90:
    print("Qualifies for monthly attendance bonus.")
else:
    print("Does not qualify for monthly attendance bonus.")
