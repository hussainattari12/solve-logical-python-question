class Car:
    __counter = 0

    def __init__(self):
        Car.__counter = Car.__counter + 1
        # self.cid = Car.__counter

    @staticmethod
    def get_count():
        return Car.__counter


maruti = Car()
print(Car.get_count())
bmw = Car()
print(Car.get_count())
honda = Car()
print(Car.get_count())

print("***************************************************************")

class Rectangle:

    def __init__(self):
        self.length = 0
        self.height = 0

    def area(self):
        return self.length * self.height

    def is_square(self):
        return True if self.length == self.height else False


# Creating object
rectangle = Rectangle()

# Setting values
rectangle.length = 10
rectangle.height = 8

print("Area:", rectangle.area())
print("Is Square:", rectangle.is_square())