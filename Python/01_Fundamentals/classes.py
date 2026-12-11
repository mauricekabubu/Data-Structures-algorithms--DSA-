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

## Class Properties
# Create a class property
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
p1 = Person("Billy",17)
print(p1.name)
print(p1.age)

# modifying properties
p1.age = 25
print(p1.age)

# deleting a property
del p1.age
print(p1.name)

try:
    print(p1.age)
except AttributeError as e:
    print(f"{str(e)}")


# Class Properties vs Object Properties
# Properties defined inside __init__() belong to each object (instance properties).

# Properties defined outside methods belong to the class itself (class properties) and are shared by all objects
class Person:
    species = "Human" # Class property
    last_name = ""
    
    def __init__(self,name):
        self.name = name # Instance property
    
p1 = Person("Ashley")
p2 = Person("Ivy")

print(p1.name)
print(p2.name)
print(p1.species)
print(p2.species)

# Modifying Class Properties
p1.last_name = "Wangui"
print(p1.last_name)
print(p2.last_name)

# Add New Properties
p1.age = 20
p1.city = "Nairobi"
p2.age = 19
p2.city = "Thika"

print(p1.age)
print(p1.city)
print(p2.age)
print(p2.city)

## Class Methods
# create a class method
class Car:
    def __init__(self,name,brand):
        self.name = name
        self.brand = brand
        
c1 = Car("MarkX","Toyota")
print(c1.name)
print(c1.brand)

# Methods with Parameters
class Calculator:
    def add(self,a,b):
        return a+b
    
    def mutiply(self,a,b):
        return a*b
    
    def divide(self, a, b):
        return a/b
    
c1 = Calculator()
print(c1.add(56,45))
print(c1.mutiply(7,8))
print(c1.divide(10,5))


# Methods Accessing Properties
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def get_info(self):
        print(f"Hello, my name is {self.name} and am {self.age} years old")
    
p1 = Person("Ashley",4)
p1.get_info()


# Methods Modifying Properties
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def happy_birthday(self):
        self.age +=1
        print(f"Happy birthday {self.name}, you are now {self.age} years old.")
        
p1 = Person("Ashley",3)
p1.happy_birthday()

## The __str__() Method
# The __str__() method is a special method that controls what is returned when the object is printed
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return f"{self.name} {self.age}"
    
p1 = Person("Tim", 26)
print(p1)

## Multiple Methods
# A class can have multiple methods that work together

class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []
    
    def add_song(self, song):
        self.songs.append(song)
        print(f"Added: {song}")
        
    def remove_song(self, song):
        if song in self.songs:
            self.songs.remove(song)
            print(f"Removed: {song}")
    def show_songs(self):
        print(f"Playlist {self.name}: ")
        for song in self.songs:
            print(f"- {song}")
            
my_playlist = Playlist("Favourites")
my_playlist.add_song("Candy Shop")
my_playlist.add_song("Daylight")
my_playlist.add_song("me and the devil")
my_playlist.show_songs()

# Delete Methods
class Person:
    def __init__(self, name):
        self.name = name
        
    def greet(self):
        print(f"Hello, {self.name}")
    
p1 = Person("Ash")
p1.greet()

del Person.greet
try:    
    p1.greet()
except AttributeError as e:
    print(f"{str(e)}")
    
# Python Magic Methods
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def __str__(self):
        return f"Person: {self.name} {self.age}"
    
p1 = Person("Tim",20)
print(p1)


## Python __repr__() Method
# The __repr__() Method
# While __str__() controls the readable, user-facing text shown when you print an object, __repr__() controls a more technical representation, meant for deve
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __repr__(self):
        return f"Person('{self.name}', '{self.age}')"
    
p1 = Person("Will",25)
print(p1)


# str__() vs __repr__()
# When a class defines both __str__() and __repr__(), print() uses __str__(), while the built-in repr() function always uses __repr__():
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return f"{self.name} {self.age}"
    
    def __repr__(self):
        return f"Person(name={self.name!r}, age={self.age})"
    
p1 = Person("Happy",20)
print(p1)
print(repr(p1))


# Change how to Compare
# Add __eq__() to define what "equal" means for your class:
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def __eq__(self, other):
        return self.name == other.name  and self.age == other.age

p1 = Person("Linus", 24)
p2 = Person("linus", 24)
print(p1==p2)


# The __add__() Method
# Magic methods can control what happens when you use an operator, like +, on your own objects. This is called operator overloading.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def __add__(self, other):
        return self.age + other.age
    
p1 = Person("Tobius", 23)
p2 = Person("Will", 34)
print(p1+p2)

# The __len__() Method
# The __len__() method controls what the built-in len() function returns for your object.
class Company:
    def __init__(self, employees):
        self.employees = employees
        
    def __len__(self):
        return len(self.employees)

c1 = Company(["Wanjiru","Ann","Kamau","Juma","Kibet"])
print(len(c1))


# The __lt__() Method
# The __lt__() method ("less than") controls what the < operator does for your own objects.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def __lt__(self, other):
        return self.age < other.age

p1 = Person("Tim", 36)
p2 = Person("Mary", 20)
print(p1 < p2)

# Sorting with __lt__()
# Python also uses __lt__() to sort objects, with functions like sorted().
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def __lt__(self, other):
        return self.age  < other.age
    
p1 = Person("Emil", 22)
p2 = Person("Tobias", 19)
p3 = Person("Linus", 15)

x = sorted([p1,p2,p3])

print(x[0].age)
print(x[0].name)

# Python __contains__() Method
class Company:
    def __init__(self, employees):
        self.employees = employees
    
    def __contains__(self, name):
        return name in self.employees
    
c1 = Company(["Emmah","Bill","Kosgei","Otieno"])
print("Emmah" in c1)
        
## Python __call__() Method
# The __call__() method lets an object be called like a function, using object() syntax.
class ClickCounter:
    def __init__(self):
        self.clicks = 0
        
    def __call__(self):
        self.clicks +=1
        return self.clicks
    
button_clicks = ClickCounter()

print(button_clicks())
print(button_clicks())
print(button_clicks())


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

# List of Magic Methods
# This tutorial covers the following magic methods. Click a method to see a full lesson with examples:

# Method	Called By	Description
# __init__()	Person(...)	Runs when a new object is created
# __str__()	print(obj), str(obj)	Controls the readable text shown for an object
# __repr__()	repr(obj)	Controls the developer-facing representation
# __eq__()	obj1 == obj2	Controls what "equal" means for the class
# __add__()	obj1 + obj2	Controls what the + operator does
# __len__()	len(obj)	Returns the "length" of an object
# __lt__()	obj1 < obj2	Controls how objects are ordered when compared or sorted
# __contains__()	item in obj	Controls what the in operator checks
# __call__()	obj(...)	Lets an object be called like a function

