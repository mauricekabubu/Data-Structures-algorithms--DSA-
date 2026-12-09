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
