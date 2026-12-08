"""
Activity 9 - Object-Oriented Programming (OOP): Lab "Try It" Solutions
Student Name: Kylle C. Tibong
Section: BSECE-1C
Student ID: TUPM_26_1183
"""

import os
import random
from abc import ABC, abstractmethod

# -------------------------------------------------------------------------
# 1. Laptop
# -------------------------------------------------------------------------
class Laptop:
    def __init__(self, brand, processor, ram):
        self.brand = brand
        self.processor = processor
        self.ram = ram

    def get_specs(self):
        return f"Brand: {self.brand} | Processor: {self.processor} | RAM: {self.ram} GB"


print(Laptop("Lenovo", "Intel Core i5", 16).get_specs())

# -------------------------------------------------------------------------
# 2. StudentRecord (encapsulation)
# -------------------------------------------------------------------------
class StudentRecord:
    def __init__(self):
        self.__grades = []

    def add_grade(self, grade):
        self.__grades.append(grade)

    def get_grades(self):
        return list(self.__grades)


record = StudentRecord()
for g in (90, 85, 88):
    record.add_grade(g)
print("Grades:", record.get_grades())
try:
    print(record.__grades)
except AttributeError as e:
    print("Direct access blocked:", e)

# -------------------------------------------------------------------------
# 3. Device / Smartphone (method overriding)
# -------------------------------------------------------------------------
class Device:
    def __init__(self, device_name):
        self.device_name = device_name

    def power_on(self):
        return f"{self.device_name} is powering on."


class Smartphone(Device):
    def power_on(self):
        return f"{self.device_name} is booting up and loading the home screen."


print(Device("Generic device").power_on())
print(Smartphone("Galaxy A54").power_on())

# -------------------------------------------------------------------------
# 4. Polymorphism with start_device()
# -------------------------------------------------------------------------
class Laptop2(Device):
    def power_on(self):
        return f"{self.device_name} is starting Windows and showing the login screen."


def start_device(device):
    print(device.power_on())


start_device(Smartphone("Galaxy A54"))
start_device(Laptop2("ThinkPad T480"))

# -------------------------------------------------------------------------
# 5. random and os
# -------------------------------------------------------------------------
print("Random number between 0 and 1:", round(random.random(), 4))
print("Operating system name:", os.name)

# -------------------------------------------------------------------------
# 6. Static method
# -------------------------------------------------------------------------
class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return celsius * 9 / 5 + 32


if __name__ == "__main__":
    celsius = float(input("Enter temperature in Celsius: "))
    print(f"{celsius} C = {round(TemperatureConverter.celsius_to_fahrenheit(celsius), 2)} F")

# -------------------------------------------------------------------------
# 7. Operator overloading (Vector)
# -------------------------------------------------------------------------
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


v1, v2 = Vector(3, 4), Vector(1, 2)
print("v1 + v2 =", v1 + v2)
print("v1 - v2 =", v1 - v2)

# -------------------------------------------------------------------------
# 8. Abstract class: Refrigerator
# -------------------------------------------------------------------------
class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass


class Refrigerator(Appliance):
    def turn_on(self):
        return "Refrigerator is now cooling."


print(Refrigerator().turn_on())
try:
    Appliance()
except TypeError as e:
    print("Cannot instantiate abstract class:", e)

# -------------------------------------------------------------------------
# 9. Method Resolution Order
# -------------------------------------------------------------------------
class A:
    def show(self):
        print("Class A")


class B(A):
    def show(self):
        print("Class B")


class C(A):
    def show(self):
        print("Class C")


class D(B, C):
    def show(self):
        print("Class D")


D().show()
print(D.mro())
