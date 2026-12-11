# Task 1, Problem 6: Generate username
full_name = input("Enter your full name: ")

# Remove spaces at ends, convert to lower, replace spaces with underscores
clean_name = full_name.strip().lower()
username = clean_name.replace(" ", "_")

print("Generated Username:", username)
