# 3. Space Complexity
# Space complexity measures how much additional memory an algorithm uses as the input grows.

# Example A: Constant Auxiliary Space – O(1)
def calculate_sum(numbers):
    total = 0
    for number in numbers:
        total+=number
    
    return total

print(calculate_sum([10,20,30]))

# Example B: Linear Auxiliary Space – O(n)
def duplicate_numbers(numbers):
    results = []
    
    for number in numbers:
        results.append(number)
        
    return results

print(duplicate_numbers([1,2,3,4,5,6]))
# The new list grows as the input grows.
# Therefore, auxiliary space complexity is O(n).
