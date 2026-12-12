# 5. Big-Omega Notation – Ω
# Big-Omega describes an asymptotic lower bound.

# Consider linear search:
def linear_search(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1

print(linear_search([2,3,4,5,6],4)) # 2

# NB: The best-case number of operations is constant. Omega(1)
# If we have to search through all elements, the growth is linear. O(n)


