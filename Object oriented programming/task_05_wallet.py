class Wallet:
    def __init__(self, initial_balance=0.0):
        self.__balance = initial_balance

    def add_money(self, amount):
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
        self.__balance += amount
        print(f"Added: {amount}")

    def spend_money(self, amount):
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
        if amount > self.__balance:
            print("Not enough balance in wallet.")
            return
        self.__balance -= amount
        print(f"Spent: {amount}")

    def display_balance(self):
        print(f"Wallet Balance: {self.__balance}")


wallet = Wallet(1000)
wallet.add_money(500)
wallet.spend_money(350)
wallet.spend_money(2000)
wallet.display_balance()
