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

