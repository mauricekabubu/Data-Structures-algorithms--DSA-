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