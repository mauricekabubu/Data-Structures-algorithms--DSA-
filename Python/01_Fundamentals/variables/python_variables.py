# Python Variables
# Creating Variables
x = 5
y = "Maurice"
print(x)
print(y)

x = 4 # x is of type int
x = "Sally" # x is of type str
print(x)

# Casting
# If you want to specify the data type of a variable, this can be done with casting.
x = str(3) # x will be '3'
y =  int(3) # y will be 3
z = float(3) # z will be 3.0
print(x,y,z)

# Get the Type
# You can get the data type of a variable with the type() function.
x = 5
y = "John"
z = 56.89
u = True
print(f"{x} is of type {type(x)}")
print(f"{y} is of type {type(y)}")
print(f"{z} is of type {type(z)}")
print(f"{u} is of type {type(u)}")

# Single or Double Quotes?
# String variables can be declared either by using single or double quotes:
x = 'Maurice' 
# x is the same as 
x = "Maurice"

# Case-Sensitive
# Variable names are case-sensitive.
a = 4
A = "Danny"
print(a)
print(A)
# A will not overwrite a

