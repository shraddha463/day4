from abc import ABC, abstractmethod


# Abstraction
class Person(ABC):

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def display_info(self):
        pass


# Inheritance
class Student(Person):

    def __init__(self, name, age, marks):
        super().__init__(name, age)
        self.__marks = marks       # Encapsulation

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        self.__marks = marks

    # Polymorphism
    def display_info(self):
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.__marks)


# Create object
student = Student("Rahul", 21, 85)

student.display_info()

# Update marks using setter
student.set_marks(90)

print("Updated Marks:", student.get_marks())