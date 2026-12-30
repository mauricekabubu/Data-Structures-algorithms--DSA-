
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