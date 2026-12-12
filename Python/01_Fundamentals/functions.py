# Python functions

# Create a function using keyword def
def myfunction():
    print("Hello from a function")

myfunction()  # Call the function

# Using return values in functions
def myfunction_with_return():
    return "Hello from a function with return"

print(myfunction_with_return())  # Call the function and print the return value

# Function with parameters and arguments
def myfunction_with_parameters(name): # Function with a parameter --> name is a parameter
    print(f"Hello, {name}!")

myfunction_with_parameters("Alice")  # Call the function with an argument --> Alice is an argument


def person(fname,lname):
    return f"{fname} {lname}"

print(person("John", "Doe"))  # Call the function with two arguments

# Default parameter values
def myfunction_with_default_parameter(name="John"):
    return f"Hello, {name}!"

print(myfunction_with_default_parameter())  # Call the function without an argument
print(myfunction_with_default_parameter("Alice"))  # Call the function with an argument


def sum(a,b):
    return a + b

print(sum(5,10))  # Call the function with two arguments

# Keyword arguments
def myfunction_with_keyword_arguments(name, age):
    return f"Hello, {name}! You are {age} years old."

print(myfunction_with_keyword_arguments(name="Alice", age=30))  # Call the function with keyword arguments

# Positional arguments
def myfunction_with_positional_arguments(name, age):
    return f"Hello, {name}! You are {age} years old."

print(myfunction_with_positional_arguments("Alice", 30))  # Call the function with positional arguments


# Passing different datatypes as arguments
def myfruits(fruits):
    for fruit in fruits:
        print(fruit)
        
my_fruits = ["apple", "banana", "cherry"]
print(myfruits(my_fruits))

# Sending a dictionary as an argument
def mydict(person):
    print(f"Name: {person['name']}, Age: {person['age']}")
    
my_person = {"name": "Alice", "age": 30}
print(mydict(my_person))

# Retrieving values from a dictionary in a function
def myfuncdict(person):
    for key, value in person.items():
        print(f"{key}: {value}")
        
my_person = {"name": "Alice", "age": 30}
print(myfuncdict(my_person))

# Return different datatypes from a function
def myfunction_datatype():
    return ["apple", "banana", "cherry"]  # Return a list


fruits = myfunction_datatype()  # Call the function and store the return value in a variable
print(fruits[0])  # Print the first element of the returned list
print(fruits[1])  # Print the second element of the returned list
print(fruits[2])  # Print the third element of the returned list


# args and kwargs

def myfunction_args(*args):
    for arg in args:
        print(arg)
        
myfunction_args("apple", "banana", "cherry")  # Call the function with multiple arguments


# Using args with regular arguments
def greeting(greet, *args):
    for name in args:
        print(f"{greet}, {name}!")
    
greeting("Hello", "Alice", "Bob", "Charlie")  # Call the function with a regular argument and multiple args

# A function that calculates the total of mutiple arguments
def mytotal(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(mytotal(5,6,7,8,9)) # Call the function with multiple arguments

# Finding maximum and minimum values using args
def mymax(*numbers):
    if len(numbers) == 0:
        return None
    max_value = numbers[0]
    for num in numbers:
        if num > max_value:
            max_value = num
            
    return max_value

print(mymax(5,6,7,8,9)) # Call the function with multiple arguments


# Using kwargs to pass a variable number of keyword arguments
def myfunction_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
        
student = {"name": "Alice", "age": 30, "city": "New York","course":"Computer Science"}
myfunction_kwargs(**student)

# Combining args and kwargs in a function
def myfunction_args_kwargs(title, *args, **kwargs):
    print(f"Title: {title}")
    for arg in args:
        print(f"Arg: {arg}")
    for key, value in kwargs.items():
        print(f"{key}: {value}")

myfunction_args_kwargs("My Function", "arg1", "arg2", name="Alice", age=30)  # Call the function with a title, multiple args, and multiple kwargs

# Unpacking dictionaries with **
def myfunction_unpacking_dict(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
        
myfunction_unpacking_dict(name="Alice", age=30, city="New York")  # Call the function with multiple keyword arguments

def unpack(fname, lname):
    return f"Hello, {fname} {lname}!"

person = {"fname":"Maurice","lname":"Kabubu"}
print(unpack(**person))

