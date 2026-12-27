# Python range
# Create a range of numbers from 0 to 9:
x = range(10)
print(x)
for y in x:
    print(y)

print("\n")
# Call range() With Three Arguments
# Create a range of numbers from 3 to 9:
x = range(3, 10, 2)
for _ in x:
    print(_)

print("\n")
# Using ranges
# Ranges are often used in for loops to iterate over a sequence of numbers.
# Iterate over each value in a range:
for i in range(10):
    print(i)

print("\n")
# Using List to Display Ranges
# Convert different ranges to lists:
print(list(range(5)))
print(list(range(1, 6)))
print(list(range(5, 20, 3)))

print("\n")
# Slicing Ranges
# Extract a subsequence from a range:
r = range(10)
print(r[2])
print(r[:3])

# Membership Testing
# Test if the numbers 6 and 7 are present in a range:
r = range(0, 10, 2)
print(6 in r)
print(7 in r)

print("\n")
# Length: Ranges support the len() function to get the number of elements in the range.
# Get the length of a range:
r = range(0, 10, 2)
print(len(r))

