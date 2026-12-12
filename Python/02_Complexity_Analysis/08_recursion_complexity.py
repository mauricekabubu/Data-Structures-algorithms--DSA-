# 8. Recursion Complexity
# Recursion occurs when a function calls itself to solve a smaller version of a problem.

# Every recursive function should have:
    # 1. Base case – stops recursion.
    # 2. Recursive case – calls the function again with a smaller problem.
# Example 1: Factorial
# Mathematical definition: n! = n \times (n-1)!
def factorial(n):
    # Base Case
    if n==0 or n==1:
        return 1
    
    # Recursive case
    return n * factorial(n - 1)

print(factorial(5)) # 120

# For factorial:
#   - Time complexity: O(n)
#   - Auxiliary space complexity: O(n), due to recursive calls on the call stack.

# Example 2: Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(6)) # 8
# This implementation has exponential time complexity: O(2^n)

## Prove it using memoization.
def fibonacci(n, memo=None):
    if memo is None:
        memo = {}
    
    if n in memo:
        return memo[n]
    
    if n <=1:
        return n
    
    memo[n] = (
        fibonacci(n-1, memo),
        fibonacci(n-2, memo)
    )
    
    return memo[n]

print(fibonacci(6)) #8

# Now:
#   - Time complexity: O(n).
#   - Auxiliary space complexity: O(n).

