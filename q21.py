from abc import ABC, abstractmethod


# Abstraction
class Vehicle(ABC):

    def __init__(self, brand, price):
        self.brand = brand
        self.__price = price       # Encapsulation

    def get_price(self):
        return self.__price

    def set_price(self, price):
        self.__price = price

    @abstractmethod
    def start(self):
        pass


# Inheritance + Polymorphism
class Car(Vehicle):

    def start(self):
        print(self.brand, "Car starts with a key")
        print("Price:", self.get_price())


class Bike(Vehicle):

    def start(self):
        print(self.brand, "Bike starts with a button")
        print("Price:", self.get_price())


# Objects
car = Car("Toyota", 800000)
bike = Bike("Honda", 100000)

car.start()
bike.start()