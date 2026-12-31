# Python - Global Variables
# Create a variable outside of a function, and use it inside the function
x = "awesome"

def func():
    print(f"Python is {x}")
    
func()

# Create a variable inside a function, with the same name as the global variable
x = "awesome"

def func():
    x = "fantastic"
    print(f"Python is {x}")
    
func()
print(f"Python is {x}")


# The global Keyword
# If you use the global keyword, the variable belongs to the global scope:
def func():
    global x
    x = "fantastic"

func()
print(f"Python is {x}")

print("\n")
# Also, use the global keyword if you want to change a global variable inside a function.
# To change the value of a global variable inside a function, refer to the variable by using the global keyword:
x = "awesome"

def myfunc():
    global x
    x = "fantastic"
    
myfunc()
print(f"Python is {x}")


