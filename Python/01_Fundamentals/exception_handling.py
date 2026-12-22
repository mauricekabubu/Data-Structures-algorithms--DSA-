# Exception Handling
# When an error occurs, or exception as we call it, Python will normally stop and generate an error message.
# The try block lets you test a block of code for errors.
# The except block lets you handle the error.
# The else block lets you execute code when there is no error.
# The finally block lets you execute code, regardless of the result of the try- and except blocks.

x = None

try:
    print(x)
except: 
    print("An Exception occurred")

# Many Exceptions
try:
  print(x)
except NameError:
  print("Variable x is not defined")
except:
  print("Something else went wrong")
  
# Else
# You can use the else keyword to define a block of code to be executed if no errors were raised:
try:
    print("Hello")
except:
    print("Something went wrong")
else:
    print("Nothing went wrong")

# Finally
# The finally block, if specified, will be executed regardless if the try block raises an error or not.
try:
    print(x)
except:
    print("Something went wrong")
finally:
    print("The 'try except' is finished")
    
try:
    f = open("demofile.txt")
    try:
        f.write("Lorum Ipsum")
    except:
        print("Something went wrong when writing to the file")
    finally:
        f.close()
except:
    print("Something went wrong when opening the file")
    
# Raise an exception
# As a Python developer you can choose to throw an exception if a condition occurs.

# To throw (or raise) an exception, use the raise keyword.
x = -1

if x < 0:
    try:
        raise Exception("Sorry, no numbers below zero")
    except Exception as e:
        print(f"{str(e)}")


x = "hello"
if not type(x) is int:
    try:
        raise TypeError("Only integers are allowed")
    except TypeError as t:
        print(f"{str(t)}")

# Handling division errors
x = 10
y = 0

try:
    print(x/y)
except ZeroDivisionError as z:
    print(f"{str(z)}")
    
