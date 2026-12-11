# Task 24: Nested Dictionary
students = {
    "student1": {"name": "Rahim", "marks": 85},
    "student2": {"name": "Karim", "marks": 90},
    "student3": {"name": "Sakib", "marks": 78}
}

print("Rahim's marks:", students["student1"]["marks"])
print("Karim's name:", students["student2"]["name"])
print("Sakib's marks:", students["student3"]["marks"])
print("Complete info for student2:", students["student2"])
