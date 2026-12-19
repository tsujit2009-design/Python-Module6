from abc import ABC, abstractmethod
import math


class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass


class Rectangle(Shape):
    def __init__(self, length=10, breadth=5):
        self.length = length
        self.breadth = breadth

    def calculate_area(self):
        area = self.length * self.breadth
        print(f"Area of Rectangle ({self.length} x {self.breadth}): {area}")


class Circle(Shape):
    def __init__(self, radius=7):
        self.radius = radius

    def calculate_area(self):
        area = math.pi * (self.radius ** 2)
        print(f"Area of Circle (radius {self.radius}): {area:.2f}")


rect = Rectangle()
rect.calculate_area()

circ = Circle()
circ.calculate_area()
