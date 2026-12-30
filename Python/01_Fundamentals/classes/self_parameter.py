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