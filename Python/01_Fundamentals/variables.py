# Variables in Python 

name = "John Doe"  # String
age = 30  # Integer
price = 19.99  # Float
is_student = True  # Boolean
registration_number = None  # NoneType
first_name, last_name = "John", "Doe"  # Multiple assignment
default_value = 42  # Default value
welcome_message = f"Hello, {name}! You are {age} years old."  # Formatted string
greeting = "Hello, " + name + "! You are " + str(age) + " years old."  # String concatenation
raw_string = r"C:\Users\JohnDoe\Documents"  # Raw string
complex_number = 3 + 4j  # Complex number
this_is_a_long_variable_name = "This is a long variable name"  # Long variable name
overflow_variable = 1000000000000000000000000000000  # Overflow variable
wildcard_variable = "_"  # Wildcard variable
empty_variable = ""  # Empty variable
boolean_variable = False  # Boolean variable

x = 5
y = 10
z = x + y
r = x * y
m = x - y
n = x / y
k = x % y
f = x ** y  # Exponentiation
g = x // y  # Floor division
h = x > y  # Greater than
j = x < y  # Less than
u = x == y  # Equal to
v = x != y  # Not equal to
c = x >= y  # Greater than or equal to
d = x <= y  # Less than or equal to
e = x and y  # Logical AND
o = x or y  # Logical OR
a = not x  # Logical NOT
p = x is y  # Identity operator
t = x is not y  # Identity operator
l = x << 2  # Left shift
r = x >> 2  # Right shift
w = x & y  # Bitwise AND
q = x | y  # Bitwise OR 
i = x ^ y  # Bitwise XOR
q = ~x  # Bitwise NOT
s = x if x > y else y  # Ternary operator
xy = [x, y]  # List
sd = (x, y)  # Tuple
pf = {x: "five", y: "ten"}  # Dictionary
st = {x, y}  # Set
op = {i for i in range(5)}  # Set comprehension


# Global variables

a = 5

def my_func():
    global a
    a += 1
    print("Inside the function, a is:", a)
    
print(f"Outside the function, a is: {a}")
print(f"Calling the function... {my_func()}")

# Local variables
def my_local_func():
    b = 10  # Local variable
    print("Inside the function, b is:", b)

print(f"Calling the function... {my_local_func()}")


print("The value of x is:", x)
print("The value of y is:", y)
print("The sum of x and y is:", z)
print("The product of x and y is:", r)
print("The difference of x and y is:", m)
print("The quotient of x and y is:", n)
print("The remainder of x and y is:", k)
print("The result of x > y is:", h)
print("The result of x < y is:", j)
print("The result of x == y is:", u)
print("The result of x != y is:", v)
print("The result of x >= y is:", c)
print("The result of x <= y is:", d)
print("The result of x and y is:", e)
print("The result of x or y is:", o)
print("The result of not x is:", a)
print("The result of x is y is:", p)
print("The result of x is not y is:", t)
print("The result of x << 2 is:", l)
print("The result of x >> 2 is:", r)
print("The result of x & y is:", w)
print("The result of x | y is:", q)
print("The result of x ^ y is:", i)
print("The result of ~x is:", q)
print("The result of the ternary operator is:", s)
print("The list containing x and y is:", xy)
print("The tuple containing x and y is:", sd)
print("The dictionary with x and y as keys is:", pf)
print("The set containing x and y is:", st)
print("The set comprehension is:", op)

