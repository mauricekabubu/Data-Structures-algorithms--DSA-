## Python Math
# Python has a set of built-in math functions, including an extensive math module, that allows you to perform mathematical tasks on numbers.
# Built-in Math Functions
# The min() and max() functions can be used to find the lowest or highest value in an iterable:

x = min(5, 10, 25)
y = max(5, 10, 25)

print(f"Min: {x}\nMax: {y}")

# The abs() function returns the absolute (positive) value of the specified number:
x = abs(-175.67)
print(x)

# The pow(x, y) function returns the value of x to the power of y (xy).
x = pow(2, 5)
print(f"Power of 2 and 5 is: {x}")


## The Math Module
# Python has also a built-in module called math, which extends the list of mathematical functions.

# To use it, you must import the math module:
import math

# The math.sqrt() method for example, returns the square root of a number:
x = math.sqrt(16)
print(f"The squareroot is: {x}")


# math.ceil() method rounds a number upwards to its nearest integer, and the math.floor() method rounds a number downwards to its nearest integer, and returns the result
x = math.ceil(1.4)
y = math.floor(1.4)

print(f"The result for math.ceil() is: {x}\nThe result for math.floor() is: {y}")

# The math.pi constant, returns the value of PI (3.14...):
x = math.pi

print(f"The PI is {x}")

