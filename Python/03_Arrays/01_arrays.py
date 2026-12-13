# Python Lists and Arrays
# Lists
# A list is a built-in data structure in Python, used to store multiple elements.

# We create lists in python using []
# Empty list
x = []

# List with initial value
y = [1, 2, 3, 4, 5]

# List with mixed types
z = [1, "hello", 3.24, True]

# List Methods
x = [9, 12, 7, 4, 11]

# Add an element:
x.append(8)

# Sort list ascending
x.sort()
print(x)

# Create Algorithms
my_array = [7, 12, 9, 4, 11, 8]
minVal = my_array[0]

for i in my_array:
    if i < minVal:
        minVal = i
        
print(f"Lowest value: {minVal}") # 4

# The algorithm above for finding the minValue is simple and fast enough for small datasets.
# But as the dataset increases the algorithm becomes slower and that's why we introduce Optimization.
# So we can say the algorithm is Linear time complexity in terms of time complexity O(n)




