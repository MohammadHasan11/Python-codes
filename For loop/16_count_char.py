# Problem 16: Count how many times a particular character appears
text = input("Enter a string: ")
target = input("Enter a character to count: ")

count = 0
for ch in text:
    if ch == target:
        count += 1

print(f"'{target}' appears {count} times.")
