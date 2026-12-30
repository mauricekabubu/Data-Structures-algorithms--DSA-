# The __str__() method
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def __str__(self):
        return f"Person: {self.name} {self.age}"
    
p1 = Person("Tim",20)
print(p1)

# __str__() Must Return a String
# __str__() must return a string. If it returns anything else, Python raises a TypeError.
# This __str__() method returns a number instead of a string, which raises an error:

class Person:
    def __init__(self, age):
        self.age = age
        
    def __str__(self):
        return self.age

p1 = Person(32)
try:
    print(p1)
except TypeError as tp:
    print(f"{str(tp)}")
    

