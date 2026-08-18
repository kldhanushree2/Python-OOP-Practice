'''Shape Calculator — Abstraction and Polymorphism
Concept: Abstraction, Inheritance and Polymorphism
Create Shape with Circle, Rectangle and Triangle as derived classes.
Shape should define area() and perimeter(). Each shape must provide its own implementation.
Create a collection containing different shapes and print the area and perimeter of every shape.'''
from abc import ABC, abstractmethod
import math
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


class Triangle(Shape):

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self):
        return self.a + self.b + self.c


c = Circle(5)
r = Rectangle(10, 5)
t = Triangle(3, 4, 5)

print(c.area())
print(c.perimeter())
print(r.area())
print(r.perimeter())
print(t.area())
print(t.perimeter())
