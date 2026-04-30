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
    def __init__(self, name, age, employee_id, salary):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.salary = salary
   
# Overriding (Polymorphysim)
    def greet(self):
        return f"Hello, I'm {self.name}, employee #{self.employee_id}."   

    def __str__(self):
        return f"Employee(name={self.name}, age={self.age}, employee_id={self.employee_id}, salary={self.salary})"

p1 = Person('Ali',18)
print(p1.greet())
print(p1)

e1 = Employee('Rahim',20,1,5000)
print(e1.greet())
print(e1)