# Q1
class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.running = False

    def start(self):
        self.running = True
        print(f"{self.make} {self.model} started.")

    def stop(self):
        self.running = False
        print(f"{self.make} {self.model} stopped.")

class Motorcycle(Vehicle):
    def __init__(self, make, model, year, has_sidecar=False):
        super().__init__(make, model, year)
        self.has_sidecar = has_sidecar

    def info(self):
        sidecar = "with sidecar" if self.has_sidecar else "no sidecar"
        print(f"{self.year} {self.make} {self.model} — {sidecar}")

# --- Test ---
m = Motorcycle("Honda", "CB500F", 2020)
m.info()
m.start()
m.stop()

# Q2
class Person:
    def __init__(self, name, age, **kwargs):
        super().__init__(**kwargs)
        self.name = name
        self.age = age

    def say_hi(self):
        print(f"Hi, I'm {self.name}, {self.age} years old.")

class Employee:
    def __init__(self, employee_id, salary, **kwargs):
        super().__init__(**kwargs)
        self.employee_id = employee_id
        self.salary = salary

    def show_pay(self):
        print(f"Employee ID: {self.employee_id}, Salary: {self.salary}")

class Developer(Person, Employee):
    def __init__(self, name, age, employee_id, salary, programming_language):
        super().__init__(name=name, age=age, employee_id=employee_id, salary=salary)
        self.programming_language = programming_language

    def code(self):
        print(f"{self.name} is coding in {self.programming_language}.")

# --- Test ---
dev = Developer("Aisha", 28, "D123", 90000, "Python")
dev.say_hi()
dev.show_pay()
dev.code()

#Q3
class Animal:
    def __init__(self, species):
        self.species = species

    def eat(self, food):
        print(f"The {self.species} eats {food}.")

class Bird(Animal):
    def __init__(self, species, wing_span_cm):
        super().__init__(species)
        self.wing_span_cm = wing_span_cm

    def eat(self, food):
        super().eat(food)
        print(f"The {self.species} pecks at the {food} delicately.")

    def fly(self):
        print(f"The {self.species} flies with a wingspan of {self.wing_span_cm} cm.")

# --- Test ---
sparrow = Bird("sparrow", 20)
sparrow.eat("seeds")
sparrow.fly()

#Q4
class Swimmer:
    def swim(self):
        print("Swims in water.")

class Walker:
    def walk(self):
        print("Walks on land.")

class Amphibian(Swimmer, Walker):
    def __init__(self, name):
        self.name = name

    def description(self):
        print(f"{self.name} can swim and walk.")

# --- Test ---
frog = Amphibian("Froggy")
frog.description()
frog.swim()
frog.walk()

# Q5
import math

class Shape:
    def area(self):
        raise NotImplementedError("Subclasses must implement area()")

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * (self.radius ** 2)

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height

def print_areas(shapes):
    for shape in shapes:
        print(f"{shape.__class__.__name__} area = {shape.area():.2f}")

# --- Test ---
shapes = [Circle(2), Rectangle(3, 4), Circle(1.5)]
print_areas(shapes)
