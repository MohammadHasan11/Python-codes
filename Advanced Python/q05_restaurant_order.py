menu = {
    "Burger": 250,
    "Pizza": 500,
    "Pasta": 300,
    "Coffee": 120,
    "Sandwich": 180
}

def show_menu():
    print("--- Menu ---")
    for item in menu:
        print(item, "- Tk.", menu[item])

show_menu()
order = {}

while True:
    item = input("Enter item name (or 'done' to finish): ").title()
    if item == "Done":
        break
    if item in menu:
        qty = int(input("Enter quantity: "))
        if qty > 0:
            if item in order:
                order[item] = order[item] + qty
            else:
                order[item] = qty
        else:
            print("Quantity must be greater than 0.")
    else:
        print("Item not available.")

subtotal = 0
print("--- Bill ---")
for item in order:
    cost = menu[item] * order[item]
    subtotal = subtotal + cost
    print(item, "x", order[item], "= Tk.", cost)

if subtotal > 1000:
    discount = subtotal * 0.10
else:
    discount = 0

after_discount = subtotal - discount
vat = after_discount * 0.05
final_bill = after_discount + vat

print("Subtotal: Tk.", subtotal)
print("Discount: Tk.", discount)
print("VAT (5%): Tk.", vat)
print("Final Bill: Tk.", final_bill)
