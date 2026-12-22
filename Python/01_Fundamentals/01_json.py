# Python JSON
# JSON is a syntax for storing and exchanging data.

# JSON is text, written with JavaScript object notation.

import json

## 1. Parse JSON - Convert from JSON to Python
# We use json.loads() when converting from json to python
# some JSON data
x = '{"name":"Maurice","age":20,"course":"Computer Science"}'

# parse x
y = json.loads(x)

# the result is a Python dictionary:
print(y["name"])
print(y["age"])
print(y["course"])


## 2. Convert from Python to JSON
# We use json.dumps() when converting from python to json
# A python object (dict) --> Dictionary:
x = {
    "name":"Ashley",
    "city":"Nairobi",
    "age":6,
    "course":"Beauty"
}

# Convert into JSON
y = json.dumps(x)

# The result is a json String
print(y)

## Convert Python objects into JSON strings, and print the values:
print(json.dumps({"name":"Herman", "age":13}))
print(json.dumps(["banana","apple","mango"]))
print(json.dumps(("apples","Ginger")))
print(json.dumps("Hello"))
print(json.dumps(42))
print(json.dumps(3.145))
print(json.dumps(True))
print(json.dumps(False))
print(json.dumps(None))


# Convert Python objects into JSON strings, and print the values:
x = {
    "name":"Kamau",
    "age":35,
    "married":True,
    "divorced":False,
    "children":("Ann","Billy"),
    "pets":None,
    "cars":[
        {"model":"BMW M5", "brand":"BMW", "mpg":27.5,
         "model":"Axela", "brand":"Mazda", "mpg":24.1,
         "model":"MarkX", "brand":"Toyota", "mpg":22.4,
         "model":"Mercedes C200", "brand":"Mercedes", "mpg":23.6}
    ]
}

print(json.dumps(f"{x}\n"))

# Use the indent parameter to define the numbers of indents
print(json.dumps(x, indent=4))
print("\n")

# Use the sort_keys parameter to specify if the result should be sorted or not
print(json.dumps(x, indent=4, sort_keys=True))



