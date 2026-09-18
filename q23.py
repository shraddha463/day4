from abc import ABC, abstractmethod


# Abstraction
class FoodItem(ABC):

    def __init__(self, name, price):
        self.name = name
        self.__price = price       # Encapsulation

    def get_price(self):
        return self.__price

    def set_price(self, price):
        self.__price = price

    @abstractmethod
    def display(self):
        pass


# Inheritance + Polymorphism
class Pizza(FoodItem):

    def display(self):
        print("Food:", self.name)
        print("Price: ₹", self.get_price())


class Burger(FoodItem):

    def display(self):
        print("Food:", self.name)
        print("Price: ₹", self.get_price())


class Biryani(FoodItem):

    def display(self):
        print("Food:", self.name)
        print("Price: ₹", self.get_price())


# Create food objects
pizza = Pizza("Cheese Pizza", 250)
burger = Burger("Veg Burger", 120)
biryani = Biryani("Chicken Biryani", 200)


# Display food items
pizza.display()
burger.display()
biryani.display()


# Order total
total = pizza.get_price() + burger.get_price() + biryani.get_price()

print("Total Order Amount: ₹", total)