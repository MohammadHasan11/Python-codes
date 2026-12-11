# Task 4, Problem 2
price_input = input("Enter product price: ")
price_float = float(price_input)
tax = price_float * 0.15
final_price = price_float + tax

print("Tax (15%):", tax)
print("Final Price with Tax:", final_price)
