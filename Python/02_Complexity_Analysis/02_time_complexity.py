## Time Complexity
# Time complexity measures how an algorithm's execution grows as the input size increases.
# We use n to represent the number of elements.

# O(1) – Constant Time -->The operation takes approximately the same number of steps regardless of the input size.
def get_first(numbers):
    return numbers[0]

numbers = [10, 20, 30, 40, 50]

print(get_first(numbers))


# O(n) – Linear Time
def print_numbers(numbers):
    for number in numbers:
        print(number)
        
numbers = [10, 20, 30, 40, 50]
print(print_numbers(numbers))

# O(n²) – Quadratic Time
def print_pairs(numbers):
    for i in numbers:
        for j in numbers:
            print(i,j)
        
numbers = [1, 2, 3]
print(print_pairs(numbers))

# O(log n) – Logarithmic Time
# Each iteration reduces the remaining search space by half.
def binary_serch(numbers, target):
    left = 0
    right = len(numbers)-1
    
    while left <=right:
        mid = (left+right) // 2
        
        if numbers[mid] == target:
            return mid
        
        elif numbers[mid] < target:
            left =  mid + 1
        
        else:
            right = mid - 1
        
    return -1

numbers = [10,]


        
        