def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

print(add_numbers(2, 4, 6, 8))
