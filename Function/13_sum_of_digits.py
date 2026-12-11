def sum_of_digits(number):
    total = 0
    for digit in str(abs(number)):
        total += int(digit)
    return total

print(sum_of_digits(1234))
