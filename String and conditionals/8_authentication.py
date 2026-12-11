# Task 2, Problem 8: Simple Authentication
saved_user = "admin"
saved_pass = "pass1234"

u_input = input("Enter username: ")
p_input = input("Enter password: ")

if u_input == saved_user and p_input == saved_pass:
    print("Login successful")
else:
    print("Invalid credentials")
