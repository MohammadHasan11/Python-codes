# Task 1, Problem 7: Character count (case insensitive)
text = input("Enter a string: ")
char = input("Enter a character to count: ")

if len(char) > 0:
    count = text.lower().count(char[0].lower())
    print(f"The character '{char[0]}' appears {count} times.")
else:
    print("No character entered.")
