amount = float(input("Enter purchase amount: "))

if amount < 0:
    print("Invalid amount")
else:
    if amount < 1000:
        discount = 0
    elif amount < 5000:
        discount = amount * 0.05
    elif amount < 10000:
        discount = amount * 0.10
    else:
        discount = amount * 0.15

    after_discount = amount - discount

    if after_discount < 3000:
        delivery = 100
    else:
        delivery = 0

    final_amount = after_discount + delivery
    print("Discount: Tk.", discount)
    print("Delivery Charge: Tk.", delivery)
    print("Final Payable Amount: Tk.", final_amount)
