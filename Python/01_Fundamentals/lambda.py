# Lambda functions in Python

# Adding 10 to an argument of a and return the result
x = lambda a: a+10
print(x(5))

# Lambda functions taking any arguments
result = lambda a,b: a*b
print(result(6,5))

# Using lambda functions
def myfunction(n):
    return lambda a: a*n


mydoubler = myfunction(2)
print(mydoubler(4))

def myfunc(n):
    return lambda a: a*n

mytripler = myfunc(3)
print(mytripler(9)) 

# Using lambda with built-in functions --> map(), filter(), sorted()
# using map in a list and lambda
numbers = [2,3,4,5,6,7,8]
doubled = list(map(lambda a: a*2, numbers))
print(doubled)

# Using filter to filter out odd numbers in list of numbers and using lambda
scores = [0,1,2,3,4,5,6,7,8,9,10,12,13,14,15,16]
odd_numbers = list(filter(lambda x: x%2 != 0, scores))
print(f"Odd numbers are: {odd_numbers}")


# Sorting using lambda functions
students = [("Ashley", 7), ("John", 9), ("Betty", 10)]
sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)

# Sort strings by length
fruits = ["apple","mango","banana","orange","melon"]
sorted_fruits_by_length = sorted(fruits, key=lambda x: len(x))
print(sorted_fruits_by_length)
