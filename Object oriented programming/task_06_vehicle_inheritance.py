class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"{self.year} {self.brand} {self.model}")

    def start_engine(self):
        print(f"{self.brand} {self.model} engine started.")


class Car(Vehicle):
    def __init__(self, brand, model, year, doors):
        super().__init__(brand, model, year)
        self.doors = doors

    def open_trunk(self):
        print(f"Opening trunk of {self.brand} {self.model} ({self.doors}-door).")


class Bike(Vehicle):
    def __init__(self, brand, model, year, engine_cc):
        super().__init__(brand, model, year)
        self.engine_cc = engine_cc

    def kick_start(self):
        print(f"Kick-starting {self.brand} {self.model} ({self.engine_cc}cc).")


class Truck(Vehicle):
    def __init__(self, brand, model, year, load_capacity):
        super().__init__(brand, model, year)
        self.load_capacity = load_capacity

    def load_cargo(self):
        print(f"Loading cargo up to {self.load_capacity} tons into {self.brand} {self.model}.")


car = Car("Toyota", "Corolla", 2022, 4)
bike = Bike("Yamaha", "R15", 2023, 155)
truck = Truck("Tata", "Prima", 2021, 15)

car.display_info()
car.start_engine()
car.open_trunk()

bike.display_info()
bike.start_engine()
bike.kick_start()

truck.display_info()
truck.start_engine()
truck.load_cargo()
