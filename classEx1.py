#Super Class
class Person:
    # constructor
    def __init__(self, name, age):
        self.name = name #Properties
        self.age = age   #Properties
    # Method
    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."
    # Magic Method
    def __str__(self):
        return f"Person(name={self.name}, age={self.age})"

#Child Class 
class Employee(Person): #Inheritance
    pass

p1 = Person('Rahim',20)
print(p1.greet())
print(p1)

