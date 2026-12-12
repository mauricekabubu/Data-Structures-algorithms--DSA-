# Decorators in Python

# Change the case of a string to upper
def myChangeCase(func):
    def myinner():
        return func().upper()
    
    return myinner

@myChangeCase
def myfunction():
    return "Hello, Maurice!"

print(myfunction()) 

# Arguments in decorated functions
def LowerCase(func):
    def lowercase(*args):
        return func(args).lower()
    
    return lowercase


def UpperCase(myfunc):
    def uppercase(*args):
        return myfunc(args).upper()
    
    return uppercase

@LowerCase
def mylowercase(*names):
    for name in names:
        return f"Hello, {name}\n"
    
@UpperCase
def myuppercase(*names):
    for name in names:
        return f"Hello, {name}\n"
    
print(f"Lowercase: {mylowercase("Kamau","Ndegwa","Otieno","Nekesa","Wambo","Chebet")}")
print(f"Uppercase: {myuppercase("Kamau","Ndegwa","Otieno","Nekesa","Wambo","Chebet")}")



# Args and kwargs in decorators
def changecasing(func):
    def myinner(*args, **kwargs):
        return func(*args, **kwargs).upper()
    return myinner

@changecasing
def greeting(name):
    return f"Hello, {name}"

print(greeting("John"))

# Decorators with Arguments
def ChangecaseStrings(n):
    def ChangecaseStrings(func):
        def myinner():
            if n == 1:
                a = func().lower()
            else:
                a = func().upper()
            
            return a
        return myinner
    return ChangecaseStrings


@ChangecaseStrings(1)
def lower():
    return f"Hello World"

@ChangecaseStrings(4)
def upper():
    return f"Hello World"

print(lower())
print(upper())


# Using mutiple decorators in one function
def UpperCasing(func):
    def myinner():
        return func().upper()
    return myinner

def addGreeting(func):
    def myinner():
        return f"Hello, {func()} have a good day!"
    return myinner

@UpperCasing
@addGreeting
def myfunctioncase():
    return "Maurice"

print(myfunctioncase())  


# Preserving function Metadata
def myfunction1():
  return "Have a great day!"

print(myfunction1.__name__)      


def changecase1(func):
  def myinner():
    return func().upper()
  return myinner

@changecase1
def myfunction2():
  return "Have a great day!"

print(myfunction2.__name__)

# Using functools.wraps that are used to preserve the original function's name and docstrings
import functools

def changecase4(func):
  @functools.wraps(func)
  def myinner():
    return func().upper()
  return myinner

@changecase4
def myfunction4():
  return "Have a great day!"

print(myfunction4.__name__)

