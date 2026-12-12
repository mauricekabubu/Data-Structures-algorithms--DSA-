# 4. Big-O Notation – O
# Big-O describes an asymptotic upper bound on an algorithm's growth.
# In introductory DSA, we commonly use it to discuss worst-case growth.

# Examples
def example(numbers):
    for number in numbers:
        print(number)
        
    for number in numbers:
        print(number)
        
example([3,5,6,7])
# Total operations: T(n) = n+n = 2n --> T(n)=O(n)

# Another example
def example(numbers):
    for number in numbers:
        print(number)
        
    for i in numbers:
        for j in numbers:
            print(i,j)

example([1,2,3])

# Complexity: T(n)=n+n^2 --> O(n^2)

