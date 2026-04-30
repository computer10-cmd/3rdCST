
class Car:
    def start(self):
        print('Car has started')


class Toyota(Car):
    def start(self):
        print('Toyota has started')

# obj1 = Car()
obj1 = Toyota()
obj1.start()