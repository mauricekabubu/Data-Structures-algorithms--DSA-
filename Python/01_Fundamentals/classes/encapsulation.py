
## Python Encapsulation
## Encapsulation is about protecting data inside a class.
# Create a private class property named __age:
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age # Private propety
    
p1 = Person("Emil", 23)
print(p1.name)
try:
    print(p1.__age) # will cause an AttributeError: 'Person' object has no attribute '__age'
except AttributeError as e:
    print(f"{str(e)}")

## Get Private Property Value
# To access a private property, you can create a getter method:
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age
    
    def get_age(self):
        return self.__age
    
p1 = Person("Tim",14)
print(p1.name)
# Accessing a private property use getter method
print(p1.get_age())

# Set Private Property Value
# Use a setter method to change a private property
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age
        
    def get_age(self):
        return self.__age
    
    def set_age(self, age):
        if age > 0:
            self.__age = age
            
        else:
            print("age must be a positive")

p1 = Person("Chris",23)
print(p1.get_age())

p1.set_age(26)
print(p1.get_age())    

## Encapsulation
# Use encapsulation to protect and validate data
class Student:
    def __init__(self, name):
        self.name = name
        self.__grade = 0
        
    def set_grade(self, grade):
        if 0 <= grade or grade>=100:
            self.__grade = grade 
        else: 
            print("Grade must be between 0 and 100.")
    
    def get_grade(self):
        return self.__grade
    
    def get_status(self):
        if self.__grade >=60:
            print("Passed!")
        else:
            print("Failed!")
            
s1 = Student("Mary")
s1.set_grade(77)
print(s1.get_grade())
print(s1.get_status())

## Protected Properties
# Create a protected property
class Person:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary
        
p1 = Person("Abel", 5500)
print(p1.name)

try:
    print(p1.__salary) # Can access, but shouldn't
except AttributeError as e:
    print(f"Can access, but shouldn't it's a protected private property\n{str(e)}")

# Private Methods
# You can also make methods private using the double underscore prefix
# Create a private method
class Calculator:
    def __init__(self):
        self.result = 0
        
    def __validate(self, num):
        if not isinstance(num, (float,int)):
            return False
        return True
    
    def add(self, num):
        if self.__validate(num):
            self.result+=num
        else:
            print("Invalid number")
            
calc = Calculator()
calc.add(10)
calc.add(5)
print(calc.result)
# calc.__validate(5) # This would cause an error

# Name Mangling
# Name mangling is how Python implements private properties and methods.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age
        
p1 = Person("Emil", 30)

# This is how Python mangles the name:
print(p1._Person__age) # Not recommended!


