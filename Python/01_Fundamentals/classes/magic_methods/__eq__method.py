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

