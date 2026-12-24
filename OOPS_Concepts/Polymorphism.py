# built in polymorphism using len() method

students = ["Suman", "Kalyan", "Rituparna"]
school = "ABC School"
grades = {"Suman": "86", "Kalyan": "90", "Rituparna": "95"}

print(len(students))
print(len(school))
print(len(grades))

# Simple method overriding

class Vehicle:
    count = 0
    def __init__(self, name, color, price):
        self.name = name
        self.color = color
        self.price = price

    @classmethod
    def license(cls):
        print("License not expired")
        cls.count += 1
        print("Count value: ", cls.count)

    def max_speed(self):
        print("80 KMPH")

    def change_gear(self):
        print("total 5 gear")

class Car(Vehicle):

    def __init__(self, name, color, price):
        print("Car init function...")
        super().__init__(name, color, price)


    def max_speed(self):
        print("120 KMPH")

    def change_gear(self):
        print("total 6 gear")

class Truck(Vehicle):

    def max_speed(self):
        print("40 KMPH")

    def change_gear(self):
        print("total 4 gear")


c = Car("Maruti", "Black", 260000)
c.max_speed()
c.change_gear()


t = Truck("Ashoke Leyland", "White", 2900000)
t.max_speed()
t.change_gear()


v = Vehicle("Bike", "Yellow", 100000)
v.max_speed()
v.change_gear()

Vehicle.license()
v.license()
c.license()
t.license()


# Override built-in function
class Shopping:
    def __init__(self, basket, buyer):
        self.basket = list(basket)
        self.buyer = buyer

    def __len__(self):
        print("This is the length function of Shopping...")
        return 1

    def __str__(self):
        print("This is the String function of Shopping...")
        return "Shopping"

obj = Shopping(["Shoes", "Dress"], "Suman")

print(len(obj))
print(obj)


# duck typing

class Ferrari:

    def fuel_type(self):
        return "Petrol"

    def max_speed(self):
        return 350

class BMW:

    def fuel_type(self):
        return "Diesel"

    def max_speed(self):
        return 240

class Tesla:

    def fuel_type(self):
        return "Electric"

    def max_speed(self):
        return 180

for car in (Ferrari(), BMW(), Tesla()):
    print(car.fuel_type())
    print(car.max_speed())


class Duck:
    def speak(self):
        return "Quack Quack"

class Robot:
    def speak(self):
        return "Beep boop"

class Rock:
    pass

def make_it_speak(thing):
    return thing.speak()

for thing in (Duck(), Robot()):
    print(make_it_speak(thing))

try:
    make_it_speak(Rock())
except Exception as e:
    print("Error: ", e)


# Polymorphism with abstract base classes

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        ...

class Circle(Shape):

    def __init__(self, radious):
        self.radious = radious

    def area(self):
        return round(3.14159 * self.radious ** 2, 2)

class Square(Shape):

    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

class Triangle(Shape):
    pass

for shape in (Square(2), Circle(2)):
    print(shape.area())

try:
    Triangle()
except Exception as e:
    print("Error: ", e)



# Method Overloading
# Python doesn't support method overloading actually, it calls the last method always

class Calculator:

    def add(self, a, b):
        return a + b

    def add(self, a,b,c):
        return a+b+c


cal = Calculator()

print(cal.add(10,20,30))

# If you really want to implement method overloading, then use keyword argument or variable argument

class Shape:
    def area(self, a, b=None):
        if b is None:
            return a * a
        else:
            return a * b

s = Shape()

print("Circle: ", s.area(10))
print("Rectangle: ", s.area(10,20))


# Operator Overloading




