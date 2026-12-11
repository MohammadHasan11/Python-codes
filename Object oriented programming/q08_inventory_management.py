inventory = {}

def add_product(pid, name, price, qty):
    inventory[pid] = {"name": name, "price": price, "qty": qty}
    print(name, "added.")

def update_quantity(pid, qty):
    if pid in inventory:
        inventory[pid]["qty"] = qty
        print("Quantity updated.")
    else:
        print("Product not found.")

def search_product(pid):
    if pid in inventory:
        p = inventory[pid]
        print("Found:", pid, p["name"], "Price:", p["price"], "Qty:", p["qty"])
    else:
        print("Product not found.")

def display_products():
    print("--- All Products ---")
    for pid in inventory:
        p = inventory[pid]
        print(pid, "-", p["name"], "| Price:", p["price"], "| Qty:", p["qty"])

def low_stock():
    print("--- Low Stock (Less than 5) ---")
    for pid in inventory:
        if inventory[pid]["qty"] < 5:
            print(pid, "-", inventory[pid]["name"], "| Qty:", inventory[pid]["qty"])

def total_value():
    total = 0
    for pid in inventory:
        total = total + inventory[pid]["price"] * inventory[pid]["qty"]
    print("Total Inventory Value:", total)


add_product("P01", "Pen", 10, 20)
add_product("P02", "Notebook", 50, 3)
add_product("P03", "Pencil", 5, 4)

update_quantity("P01", 25)
search_product("P02")
display_products()
low_stock()
total_value()
