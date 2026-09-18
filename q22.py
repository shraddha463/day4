from abc import ABC, abstractmethod


# Abstraction
class LibraryItem(ABC):

    def __init__(self, title):
        self.title = title
        self.__available = True       # Encapsulation

    def get_available(self):
        return self.__available

    def set_available(self, status):
        self.__available = status

    @abstractmethod
    def display(self):
        pass


# Inheritance + Polymorphism
class Book(LibraryItem):

    def display(self):
        print("Book:", self.title)
        print("Available:", self.get_available())


class Magazine(LibraryItem):

    def display(self):
        print("Magazine:", self.title)
        print("Available:", self.get_available())


# Objects
book = Book("Python Programming")
magazine = Magazine("Technology Today")

book.display()
magazine.display()

# Borrow the book
book.set_available(False)

print("\nAfter borrowing the book:")
book.display()