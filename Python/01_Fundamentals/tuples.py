# Python tuples

# Create a tuple
mytuple = ("apple", "banana", "cherry")
print(mytuple)

# Tuples allow duplicates
thistuple = ("apple", "banana", "cherry", "apple", "cherry")
print(thistuple)

# Tuple Length
thistuple = ("apple", "banana", "cherry")
print(len(thistuple))

# Create Tuple With One Item
thistuple = ("apple",)
print(type(thistuple))

#NOT a tuple
thistuple = ("apple")
print(type(thistuple))

# Create an Empty tuple
thistuple = ()
print(type(thistuple))

# The tuple() Constructor --> used to create a tuple
thistuple = tuple(("apple", "banana", "cherry")) # note the double round-brackets
print(thistuple)

# Accessing Tuple Items
thistuple = ("apple", "banana", "cherry")
print(thistuple[1])

# Negative indexing
thistuple = ("apple", "banana", "cherry")
print(thistuple[-1])

# Range of indexes
thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[2:5])

thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[:4])

thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[2:])

# Change tuple values

# 1. Convert the tuple into a list to be able to change it
x = ("apple", "banana", "cherry")
y = list(x)
y[1]="kiwi"
x = tuple(y)
print(x)

# 2. Convert into a list: Just like the workaround for changing a tuple, you can convert it into a list, add your item(s), and convert it back into a tuple.
thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.append("orange")
thistuple = tuple(y)
print(thistuple)


# 3.  Add tuple to a tuple. You are allowed to add tuples to tuples, so if you want to add one item, (or many), create a new tuple with the item(s), and add it to the existing tuple
thistuple = ("apple", "banana", "cherry")
y = ("orange","mango",)
thistuple += y
print(thistuple)

# 4. Remove Items from a tuple
thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.remove("apple")
thistuple = tuple(y)
print(thistuple)

# 5. Use del keyword can delete the tuple completely
thistuple = ("apple", "banana", "cherry")
del thistuple
try:    
    print(thistuple) #this will raise an error because the tuple no longer exists
except NameError as n:
    print(f"{str(n)}")
    

# Unpacking a Tuple
fruits = ("apple", "banana", "cherry")

(green, yellow, red) = fruits

print(green)
print(yellow)
print(red)

# Using Asterisk*
fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")

(green, yellow, *red) = fruits

print(green)
print(yellow)
print(red)

fruits = ("apple", "mango", "papaya", "pineapple", "cherry")

(green, *tropic, red) = fruits

print(green)
print(tropic)
print(red)

# Loop Through a Tuple
thistuple = ("apple", "banana", "cherry")
for x in thistuple:
    print(x)

# Loop Through the Index Numbers
thistuple = ("apple", "banana", "cherry")
for i in range(len(thistuple)):
    print(thistuple[i])

# Using a While Loop
thistuple = ("apple", "banana", "cherry")
i = 0
while i < len(thistuple):
    print(thistuple[i])
    i+=1
    
# Python - Join Tuples

# 1. Joining tuples using the + sign operator
tuple1 = ("a", "b" , "c")
tuple2 = (1, 2, 3)

tuple3 = tuple1+tuple2
print(tuple3)

# Mutiply tuples
fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2

print(mytuple)

# Tuple Methods
# 1. count() --> Returns the number of times a specified value occurs in a tuple
# 2. index() --> Searches the tuple for a specified value and returns the position of where it was found
