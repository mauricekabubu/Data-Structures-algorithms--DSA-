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

