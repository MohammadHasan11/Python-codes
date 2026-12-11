# Task 1, Problem 1: Sentence analysis
text = input("Enter a sentence: ")
length = len(text)
first_char = text[0] if length > 0 else ""
last_char = text[-1] if length > 0 else ""
space_count = text.count(" ")

print("Length of sentence:", length)
print("First character:", first_char)
print("Last character:", last_char)
print("Total spaces:", space_count)
