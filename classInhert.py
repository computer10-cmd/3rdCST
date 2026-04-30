
class Animal :
    # Constructor
    def __init__(self,name):
        self.name  = name # self.name is a properties
        print(self.name + " was adopted")

    #Simple Method
    def run(self):
        print("Animal is Running")

# Inheritance
class Dog(Animal):
    #Simple Method
    def bark(self):
        print("Dog is Barking")

# Example of Polymorphism
class Turtle(Animal):

    # Polymorphism
    def run(self):
        print("Turtle is Running")

# Creating Class Object
# ObjectName = Constructor()
ani1 = Dog("Tommy")
ani1.run()
ani1.bark()

t = Turtle("Turtle1")
t.run()