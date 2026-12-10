# Implementation of recursion in python --> A mathematical and programming concept

def countdown(n):
    if n<=0:
        print("Done!")
    else:
        print(n)
        countdown(n-1)
        
countdown(5)


# Base case and Recursive case 
# Base case --> A condition that stops the recursion
# Recursive case --> The function calling itself with a modified argument
def factorial(n):
    # Base case
    if n==0 or n==1:
        return 1
    
    else:
        return n*factorial(n-1)
    
print(factorial(5))

# Fibonacci sequence --> each number is the sum of two preceeding numbers
def fibonacci(n):
    if n<=1:
        return n
    else:
        return fibonacci(n-1)+fibonacci(n-2)

print(fibonacci(7))

# Recursion with lists
def sum_lists(numbers):
    if len(numbers) == 0:
        return 0
    
    else:
        return numbers[0] + sum_lists(numbers[1:])
    
my_list = [1,2,3,4,5]
print(sum_lists(my_list))

# Finding Max in a list
def find_max(numbers):
    if len(numbers) == 1:
        return numbers[0]
    
    else:
        max_of_rest = find_max(numbers[1:])
        return numbers[0] if numbers[0]>max_of_rest else max_of_rest
    
my_numbers = [3,7,9,2,1]
print(find_max(my_numbers))

# Recursion Depth Limit
import sys

# Check Recursion Depth limit
print(sys.getrecursionlimit())

# You can increase recursion limit also but can cause crashes
sys.setrecursionlimit(2000)
print(sys.getrecursionlimit())

