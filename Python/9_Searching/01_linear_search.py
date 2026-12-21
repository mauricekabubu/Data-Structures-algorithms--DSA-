# Linear Search with Python

# Implement Linear Search in Python
mylist = [3, 7, 2, 9, 5, 1, 8, 4, 6]

if 4 in mylist:
    print("Found!")

else:
    print("Not Found!")
    
# Find the index of a value in a list
def linearSearch(arr, targetVal):
    for i in range(len(arr)):
        if arr[i] == targetVal:
            return i

mylist = [3, 7, 2, 9, 5, 1, 8, 4, 6]
x = 4

result = linearSearch(mylist,x) # argument mylist == parameter arr and argument x == parameter targetVal

if result != -1:
    print(f"Found at index: {result}")

else:
    print("Not Found!")
    
    