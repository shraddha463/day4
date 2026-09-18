class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def display_vehicle(self):
        print("Brand:", self.brand)


class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

    def display_car(self):
        self.display_vehicle()
        print("Model:", self.model)


car = Car("Toyota", "Fortuner")

car.display_car()