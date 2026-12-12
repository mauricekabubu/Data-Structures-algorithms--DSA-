## 1. Introduction to Algorithms
# An algorithm is a sequence of instructions used to solve a particular problem.
# For example, suppose we want to find a number in a list.
# There are different ways to achieve this.

# Algorithm 1: Linear Search
def linear_search(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1
    
numbers = [10,20,30,40,50]
result = linear_search(numbers, 30)
print(result) #2

# Algorithm 2: Binary Search
def binary_search(numbers, target):
    left = 0
    right = len(numbers)-1
    
    while left <=right:
        mid = (left+right)//2
        
        if numbers[mid] == target:
            return mid
        
        elif numbers[mid] < target:
            left = mid + 1
            
        else:
            right = mid - 1
    return -1

numbers = [10, 20, 30, 40, 50]
results = binary_search(numbers, 40)
print(results) #3
        