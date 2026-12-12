# 6. Big-Theta Notation – Θ
# Big-Theta describes a tight asymptotic bound: both upper and lower bounds grow at the same rate.

# Example:
def calculate_total(numbers):
    total = 0 
    
    for number in numbers:
        total+=number
    
    return total

print(calculate_total([3,5,6,8]))
# Regardless of the values in the list, the function processes every element.
# Therefore: Theta(n)



