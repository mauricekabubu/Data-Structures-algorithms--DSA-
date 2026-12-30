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
