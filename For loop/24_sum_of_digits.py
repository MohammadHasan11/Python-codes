# Problem 24: Calculate the sum of digits of a positive integer using a for loop
num_str = input("Enter a positive integer: ")
digit_sum = 0

for ch in num_str:
    if ch.isdigit():
        digit_sum += int(ch)

print("Sum of digits:", digit_sum)
