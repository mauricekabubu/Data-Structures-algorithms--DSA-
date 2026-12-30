

## Python Inheritance
# Inheritance allows us to define a class that inherits all the methods and properties from another class.
# Parent class is the class being inherited from, also called base class.
# Child class is the class that inherits from another class, also called derived class.

# Create a Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def printname(self):
        print(self.name, self.age)
    
#Use the Person class to create an object, and then execute the printname method:
x = Person("John", 26)
x.printname()

# Create a Child Class
# To create a class that inherits the functionality from another class, send the parent class as a parameter when creating the child class:
class Student(Person):
    pass

s1 = Student("Olsen", 23)
s1.printname()

# Add the __init__() function to the Student class:
class Student(Person):
    def __init__(self, name, age):
        Person.__init__(self, name, age)
        
s1 = Student("Kim",34)
s1.printname()

# Use the super() Function
# Python also has a super() function that will make the child class inherit all the methods and properties from its parent:
class Student(Person):
    def __init__(self, name, age, year):
        super().__init__(name, age)
        self.graduationyear = year
        
    def welcome(self):
        print("Welcome", self.name, self.age, "to the class of", self.graduationyear)
        
s1 = Student("Nimrod", 35, 2023)
s1.printname()
s1.welcome()

