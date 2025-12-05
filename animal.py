from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def DisplayType(self):
        pass
    def DisplayColor(self):
        print("Animals can be of different colors.")

class Human(Animal):
    def DisplayType(s):
        print("There are a lot of different species of animals.")

class Dog(Animal):
    def DisplayType(s):
        print("Some animals are dangereous.")

obj1 = Human()
obj1.DisplayType()

obj2 = Dog()
obj2.DisplayType()