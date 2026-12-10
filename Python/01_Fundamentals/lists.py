# Python lists

# Determining the length of a list
my_list = ["apple","banana","Cherry","mango","pineapple"]
print(len(my_list))

# Accessing items in a list
thislist = ["apple", "banana", "cherry","pineapple","kiwi","plums","pears"]
print(thislist[1])
print(thislist[-1])
print(thislist[2:5])
print(thislist[:4])
print(thislist[-4:-1])

# Change list items
thislist[1] = "blackcurrant"
print(thislist)

# Change range of item values
thislist[1:2] = ["blackcurrant", "watermelon"]
print(thislist)

# Inserting more items into lists using insert() method
thislist.insert(1,"pawpaw")
print(thislist)

# Adding list items into a list using append() method
thislist.append("orange")
print(thislist)

# Extend list is appending items from one list to another
mylist = ["bmw","mercedes","toyota"]
yourlist = ["mazda","hundai","tesla"]
mylist.extend(yourlist)
print(mylist)

# Remove items in a list using the remove() method
thislist = ["apple", "banana", "cherry"]
thislist.remove("banana")
print(thislist)

# Using pop() method which removes a specified item in list using indexes
thislist = ["apple", "banana", "cherry"]
thislist.pop(2)
print(thislist)

# We also use del to remove a specified index
thislist = ["apple", "banana", "cherry"]
del thislist[0]
print(thislist)

thislist = ["apple", "banana", "cherry"]
del thislist

# Use clear() method is used to clear the entire list
thislist = ["apple", "banana", "cherry"]
thislist.clear()
print(thislist)

# Looping through a list
thislist = ["apple", "banana", "cherry"]
for x in thislist:    
    print(x)
  
  
# Loop through their index numbers 
thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):  
    print(thislist[i])
    
# using while loop
thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):    
    print(thislist[i])
    i = i + 1
    
thislist = ["apple", "banana", "cherry"]
[print(x) for x in thislist]

# Python - List Comprehension
# 1. This block of code without comprehsion
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
    if "a" in x:
        newlist.append(x)
print(newlist)

# 2. This block of code with comprehsion
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if "a" in x]
print(newlist)


newlist = [x for x in range(10) if x < 5]
print(newlist)

newlist = [x if x != "banana" else "orange" for x in fruits]
print(newlist)

# Python - Sort Lists

# 1. Sort List Alphanumerically
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()
print(thislist)

thislist = [100, 50, 65, 82, 23]
thislist.sort()
print(thislist)

# Sort Descending
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort(reverse=True)
print(thislist)

thislist = [100, 50, 65, 82, 23]
thislist.sort(reverse = True)
print(thislist)

# Customize Sort Function
def myfunc(n):    
    return abs(n - 50)

thislist = [100, 50, 65, 82, 23]
thislist.sort(key = myfunc)
print(thislist)

# Case Insensitive Sort
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort()
print(thislist)


thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort(key=str.lower)
print(thislist)

# Reverse Order we use the reverse() method to reverse the current sorting order of elements
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.reverse()
print(thislist)

# Copying lists

# 1. Use the copy() method
thislist = ["apple", "banana", "cherry"]
mylist = thislist.copy()
print(mylist)

# 2. Use the list() method
thislist = ["apple", "banana", "cherry"]
mylist = list(thislist)
print(mylist)

# 3. Use the slice Operator
thislist = ["apple", "banana", "cherry"]
mylist = thislist[:]
print(mylist)

# Join Two Lists ways

# 1. Join two list using the + operator
list1 = ["a","b","c","d"]
list2 = [1,2,3,4]

list3 = list1 + list2
print(list3)

# 2. appending all the items from list2 into list1, one by one
list1 = ["a","b","c","d"]
list2 = [1,2,3,4]

for x in list2:
    list1.append(x)
print(list1)

# 3. Use the extend() method, where the purpose is to add elements from one list to another list
list1 = ["a","b","c","d"]
list2 = [1,2,3,4]

list1.extend(list2)
print(list1)

# List methods used in lists
# 1. append() --> Adds an element at the end of the list
# 2. clear() --> Remove all elements in a list
# 3. copy() --> returns a copy of a list
# 4. count() --> returns the number of elements in the specified value
# 5. extend() --> Add the elements of a list (or any iterable), to the end of the current list
# 6. index() --> Returns the index of the first element with the specified value
# 7. insert() --> Adds an element at the specified position
# 8. remove() --> Removes the element at the specified position
# 9. reverse() --> Reverses the order of the list
# 10. sort() --> Sorts the list

