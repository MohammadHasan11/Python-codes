# Task 2, Problem 10: Ticket Price Rules
age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age entered! Negative age is rejected.")
elif age < 5:
    print("Ticket Price: Free")
elif age <= 12:
    print("Ticket Price: Tk 100")
elif age <= 59:
    print("Ticket Price: Tk 200")
else:
    print("Ticket Price: Tk 100")
