from abc import ABC, abstractmethod


class Employee(ABC):

    @abstractmethod
    def calculate_salary(self):
        pass


class FullTimeEmployee(Employee):

    def calculate_salary(self):
        print("Full-time salary: ₹40,000")


class PartTimeEmployee(Employee):

    def calculate_salary(self):
        print("Part-time salary: ₹20,000")


employee1 = FullTimeEmployee()
employee2 = PartTimeEmployee()

employee1.calculate_salary()
employee2.calculate_salary()