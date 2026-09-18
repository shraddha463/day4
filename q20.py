from abc import ABC, abstractmethod


# Abstraction
class Employee(ABC):

    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary       # Encapsulation

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        self.__salary = salary

    @abstractmethod
    def calculate_salary(self):
        pass


# Inheritance + Polymorphism
class Developer(Employee):

    def calculate_salary(self):
        print("Developer:", self.name)
        print("Salary:", self.get_salary())


class Manager(Employee):

    def calculate_salary(self):
        print("Manager:", self.name)
        print("Salary:", self.get_salary())


# Objects
developer = Developer("Rahul", 40000)
manager = Manager("Amit", 60000)

developer.calculate_salary()
manager.calculate_salary()