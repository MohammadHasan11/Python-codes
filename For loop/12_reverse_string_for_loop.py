# Problem 12: Reverse a string using a for loop
text = input("Enter a string: ")
rev_text = ""

for ch in text:
    rev_text = ch + rev_text

print("Reversed string:", rev_text)
