def calculate_bill(units):
    if units <= 100:
        bill = units * 5
    elif units <= 200:
        bill = 100 * 5 + (units - 100) * 7
    elif units <= 300:
        bill = 100 * 5 + 100 * 7 + (units - 200) * 8
    else:
        bill = 100 * 5 + 100 * 7 + 100 * 8 + (units - 300) * 10
    return bill + 100


name = input("Enter customer name: ")
units = float(input("Enter units consumed: "))

if units < 0:
    print("Invalid units")
else:
    total = calculate_bill(units)
    print("Customer Name:", name)
    print("Units Consumed:", units)
    print("Total Bill: Tk.", total)
