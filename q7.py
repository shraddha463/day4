class Animal:
    def eat(self):
        print("Animal eats food")


class Dog(Animal):
    def bark(self):
        print("Dog barks")


class Puppy(Dog):
    def play(self):
        print("Puppy plays")


puppy = Puppy()

puppy.eat()
puppy.bark()
puppy.play()