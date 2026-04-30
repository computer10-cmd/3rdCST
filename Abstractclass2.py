from abc import ABC, abstractmethod

class Car(ABC) : # Abstruct
    @abstractmethod
    def start(self):
        pass

# Inheritance
class Toyota(Car):
    def start(self):
        print("Toyota")

# Creating Class Object
# ObjectName = Constructor()
t1 = Toyota()
t1.start()


