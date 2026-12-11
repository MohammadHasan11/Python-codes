def calculate_interest(principal, rate, time=1):
    return (principal * rate * time) / 100

print(calculate_interest(1000, 5))
print(calculate_interest(1000, 5, 3))
