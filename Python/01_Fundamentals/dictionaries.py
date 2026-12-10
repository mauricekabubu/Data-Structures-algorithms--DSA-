# Python Dictionaries

# print and create a dictionary
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict)

# Dictionary items
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict["brand"])

# Dictionary Length by using len() method
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

print(len(thisdict))


# Use type() method to Print the data type of a dictionary
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(type(thisdict))

# The dict() Constructor to create a dictionary
thisdict = dict(name="John", age=20, course="Computer science")
print(thisdict)

# Python Collections (Arrays)
# There are four collection data types in the Python programming language:

# List is a collection which is ordered and changeable. Allows duplicate members.
# Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
# Set is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
# Dictionary is a collection which is ordered** and changeable. No duplicate members.

# Python - Access Dictionary Items
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict["model"]
print(x)

# Get keys using the keys() method
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

x = thisdict.keys()
print(x)

# Make changes to the original dictionary
car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = car.keys()

print(x) #before the change

car["color"] = "white"

print(x) #after the change

# Get values using the values() method
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

x = thisdict.values()
print(x)

# Making changes in a dict 
car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = car.values()

print(x) #before the change

car["year"] = 2020

print(x) #after the change


# Get items using the items() method will return each item in a dictionary, as tuples in a list.
car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = car.items()
print(x) # before the change

car["year"] = 2020

print(x) #after the change

# Adding a new item to the original dictionary
car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.items()

print(x) #before the change

car["color"] = "red"

print(x) #after the change

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

if "model" in thisdict:
    print("Yes model exists")

# Python - Change Dictionary Items
# 1. You can change the value of a specific item by referring to its key name
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

thisdict["year"] = "2026"
print(thisdict)


# Update a dictionary using the update() method will update the dictionary with the items from the given argument.
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}
thisdict.update({"year": 2020})
print(thisdict)

# Adding an item to the dictionary is done by using a new index key and assigning a value to it:
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

thisdict["color"] = "red"
print(thisdict)

# Update Dictionary
# The update() method will update the dictionary with the items from a given argument. If the item does not exist, the item will be added.
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

thisdict.update({"color": "red"})
print(thisdict)

# Removing Items
# 1. The pop() method removes the item with the specified key name
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

thisdict.pop("model")
print(thisdict)

# 2. The popitem() method removes the last inserted item 
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

thisdict.popitem()
print(thisdict)

# 3. The del keyword removes the item with the specified key name
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

del thisdict["model"]
print(thisdict)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
del thisdict

try:
    print(thisdict) #this will cause an error because "thisdict" no longer exists.
except NameError as e:
    print(f"{str(e)}")
    
# 4. The clear() method empties the dictionary
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

thisdict.clear()
print(thisdict)

# Python - Loop Dictionaries
# Loop Through a Dictionary
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

# printing all key names in the dict one by one
for x in thisdict:
    print(x)

# You can also use the keys() method to return values of a dictionary:
for x in thisdict.keys():
    print(x)

# printing all values in the dict one by one
for x in thisdict:
    print(thisdict[x])

# You can also use the values() method to return values of a dictionary
for x in thisdict.values():
    print(x)
    
# Loop through both keys and values, by using the items() method
for key, value in thisdict.items():
    print(key, value)
    
# Copy a Dictionary
# 1. Make a copy of a dictionary with the copy() method
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

mydict = thisdict.copy()
print(mydict)

# 2. Make a copy of a dictionary with the dict() function
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}
mydict = dict(thisdict)
print(mydict)


## Python - Nested Dictionaries
# Creating a nested dictionary
family = {
    "first":{
        "fname":"Benson",
        "lname":"Ndegwa",
        "age":30,
        "occupation":"Business man"
    },
    "second":{
        "fname":"Grace",
        "lname":"Ngima",
        "age":30,
        "occupation":"Beauty Business"
    },
    "third":{
        "fname":"Maurice",
        "lname":"Burunje",
        "age":20,
        "occupation":"Computer scientist"
    }
}

print(family)

# Access Items in Nested Dictionaries
print(family["first"]["fname"])
print(family["second"]["fname"])
print(family["third"]["fname"])

print(family["third"]["occupation"])

# Loop Through Nested Dictionaries
for x, obj in family.items():
    print(x)
    
    for y in obj:
        print(f"{y} : {obj[y]}")
        
# Dictionary Methods
# Python has a set of built-in methods that you can use on dictionaries.

# Method	Description
# clear()	Removes all the elements from the dictionary
# copy()	Returns a copy of the dictionary
# fromkeys()	Returns a dictionary with the specified keys and value
# get()	Returns the value of the specified key
# items()	Returns a list containing a tuple for each key value pair
# keys()	Returns a list containing the dictionary's keys
# pop()	Removes the element with the specified key
# popitem()	Removes the last inserted key-value pair
# setdefault()	Returns the value of the specified key. If the key does not exist: insert the key, with the specified value
# update()	Updates the dictionary with the specified key-value pairs
# values()	Returns a list of all the values in the dictionary

