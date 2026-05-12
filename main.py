class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Animal makes a sound"


class Dog(Animal):
    def speak(self):
        return "Dog barks"


animal = Animal("Generic")
dog = Dog("Buddy")

print(animal.speak())
print(dog.speak())

#====================================================================================
print("Task2==========================================================================\n")
class Flyable:
    def fly(self):
        print("Duck can fly")


class Swimmable:
    def swim(self):
        print("Duck can swim")


class Duck(Flyable, Swimmable):
    pass


duck = Duck()
duck.fly()
duck.swim()

#============================================================================================
print("Task3==================================================================================\n")
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Student(Person):
    def __init__(self, name, age, major):
        super().__init__(name, age)
        self.major = major

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Major: {self.major}")


student = Student("Alice", 20, "Computer Science")
student.display_info()
#============================================================================================
print("Task4==================================================================================\n")
class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def show_engine(self):
        print(f"Engine power: {self.horsepower} HP")


class Car:
    def __init__(self, brand, engine):
        self.brand = brand
        self.engine = engine

    def show_car(self):
        print(f"{self.brand} has engine power: {self.engine.horsepower} HP")


engine = Engine(300)
car = Car("BMW", engine)

car.show_car()
#============================================================================================
print("Task5==================================================================================\n")
class Shape:
    def area(self):
        return 0


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


rectangle = Rectangle(4, 5)
circle = Circle(5)

print(f"Rectangle area: {rectangle.area()}")
print(f"Circle area: {circle.area()}")
#============================================================================================
print("Task6==================================================================================\n")
class Person:
    def __init__(self, name):
        self.name = name

    def get_role(self):
        return "Person"


class Teacher(Person):
    def get_role(self):
        return "Teacher"


class Student(Person):
    def get_role(self):
        return "Student"


class School:
    def __init__(self):
        self.people = []

    def add_person(self, person):
        self.people.append(person)

    def show_people(self):
        for person in self.people:
            print(f"{person.name} is a {person.get_role()}")


school = School()
school.add_person(Teacher("Alice"))
school.add_person(Student("Bob"))

school.show_people()
#============================================================================================
print("Task7==================================================================================\n")
import math_tools

#============================================================================================
print("Task8==================================================================================\n")
from math_tools import square, cube

print("Square:", square(5))
print("Cube:", cube(5))
#============================================================================================
print("Task9==================================================================================\n")
from math import sqrt, factorial

num = int(input("Enter number: "))

print(f"Square root: {sqrt(num):.3f}")
print(f"Factorial: {factorial(num)}")
#============================================================================================
print("Task10==================================================================================\n")
import random as rnd
print("Random integer:", rnd.randint(1, 100))
#============================================================================================
print("Task11==================================================================================\n")
import greetings
import calculator
#============================================================================================
print("Task12==================================================================================\n")
import re

def is_valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email) is not None

print(is_valid_email("test@gmail.com"))   # True
print(is_valid_email("hello@com"))        # False