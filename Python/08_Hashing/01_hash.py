# Hash Tables with Python

# Step 1: Create an Empty List
my_list = [None, None, None, None, None, None, None, None, None, None]

# Step 2: Create a Hash Function
# Create a Hash Function that sums the Unicode numbers of each character and return a number between 0 and 9:
def hash_function(value):
    sum_of_chars = 0
    for char in value:
        sum_of_chars += ord(char)
    
    return sum_of_chars % 10

print("'Bob' has hash code:", hash_function('Bob'))
print(275%10)

# Step 3: Inserting an Element
# According to our hash function Bob should be stores at index 5
def add(name):
    index = hash_function(name)
    my_list[index] = name
    
add("Bob")
add('Pete')
add('Jones')
add('Lisa')
add('Siri')
print(my_list)

# Step 4: Looking up a name
def contains(name):
    index = hash_function(name)
    return my_list[index] == name

print("'Pete' is in the Hash Table:", contains('Pete'))

# Step 5: Handling collisions
my_list = [
  [],
  [],
  [],
  [],
  [],
  [],
  [],
  [],
  [],
  []
]

def add_name(name):
    index = hash_function(name)
    my_list[index].append(name)
    
add_name('Bob')
add_name('Pete')
add_name('Jones')
add_name('Lisa')
add_name('Siri')
add_name('Stuart')
print(my_list)

# This is the result 
my_list = [[None],['Jones'],
  [None],
  ['Lisa', 'Stuart'],
  [None],
  ['Bob'],
  [None],
  ['Siri'],
  ['Pete'],
  [None]
]

