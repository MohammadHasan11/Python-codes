balance = 20000

while True:
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    choice = input("Enter choice (1-4): ")

    if choice == "1":
        print("Available Balance: Tk.", balance)

    elif choice == "2":
        amount = float(input("Enter deposit amount: "))
        if amount > 0:
            balance = balance + amount
            print("Deposited successfully. New balance: Tk.", balance)
        else:
            print("Amount must be positive.")

    elif choice == "3":
        amount = float(input("Enter withdrawal amount: "))
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > balance:
            print("Insufficient balance.")
        else:
            balance = balance - amount
            print("Withdrawn successfully. New balance: Tk.", balance)

    elif choice == "4":
        print("Thank you for using ATM.")
        break

    else:
        print("Invalid choice.")
