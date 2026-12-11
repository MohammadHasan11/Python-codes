# Task 1, Problem 4: Palindrome check
word = input("Enter a word: ")
# Checking without case sensitivity
clean_word = word.lower()

if clean_word == clean_word[::-1]:
    print(f"'{word}' is a palindrome.")
else:
    print(f"'{word}' is not a palindrome.")
