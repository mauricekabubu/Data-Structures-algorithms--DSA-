## 7. Best, Average and Worst Cases
def linear_search(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1

numbers = [10, 20, 30, 40, 50]

print(linear_search(numbers, 10)) # Complexity: O(1) --> Constant, Best case 
print(linear_search(numbers, 30)) # Complexity: O(n) --> Linear, Average case
print(linear_search(numbers, 50)) # Complexity: O(n) --> Linear, Worst case
