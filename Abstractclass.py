
from abc import ABC, abstractmethod

class Animal(ABC) : # Abstruct
    # Constructor
    def __init__(self,name):
        self.name  = name # self.name is a properties
        print(self.name + " was adopted")

    @abstractmethod
    def run(self):
        pass

# Inheritance
class Dog(Animal):
    #Simple Method
    def run(self):
        print("Dog is Running")

# Creating Class Object
# ObjectName = Constructor()
d = Dog("Tommy")
d.run()


