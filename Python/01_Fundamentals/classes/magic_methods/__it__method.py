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

