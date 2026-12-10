# Python OOP
# Python Classes/Objects

# Create a class 
class MyClass:
    x = 5
    
# Create an Object 
p1 = MyClass()
p2 = MyClass()
p3 = MyClass()

del p1
try:
    print(p1.x)
except NameError as e:
    print(f"{str(e)}")
print(p2.x)
print(p3.x)

# Python __init__() Method
# The __init__() method is used to assign values to object properties, or to perform operations that are necessary when the object is being created.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
p1 = Person("Ashley",3)
print(p1.name)
print(p1.age)


# Default Values in __init__()
class Person:
    def __init__(self, name, age=20):
        self.name = name
        self.age = age

p1 = Person("Ashley")
p2 = Person("Mark",19)
print(p1.name, p1.age)
print(p2.name, p2.age)

# Create a Person class with multiple parameters
class Person:
    def __init__(self, name, age, city, country):
        self.name = name
        self.age = age
        self.city = city
        self.country = country
    
p1 = Person("Bob", 20, "Nairobi", "Kenya")
print(p1.name)
print(p1.age)
print(p1.country)
print(p1.city)


# The self Parameter
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age 
    
    def greet(self):
        print(f"Hello, my name is {self.name} and am {self.age} years old")
    
p1 = Person("Alice",20)
p1.greet()

# The self parameter links the method to the specific object
class Car:
    def __init__(self, name):
        self.name = name
    
    def naming(self):
        print(self.name)
        
c1 = Car("BMW")
c1.naming()

# Accessing Properties with self
class Car:
    def __init__(self, name, brand, model):
        self.name = name
        self.brand = brand
        self.model = model
    
    def display_info(self):
        print(f"{self.name} {self.brand} {self.model}")

c1 = Car("Axela","Mazda","2026")
c1.display_info()

# Calling Methods with self
class Person:
    def __init__(self,name):
        self.name = name
        
    def greet(self):
        return f"Hello {self.name}"
    
    def welcome(self):
        message = self.greet()
        return f"{message}, welcome to our website."
    
p1 = Person("William")
print(p1.welcome())

# properties are variables that belong to a class. They store data for each object created from the class.
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("Emil", 36)

print(p1.name)
print(p1.age)