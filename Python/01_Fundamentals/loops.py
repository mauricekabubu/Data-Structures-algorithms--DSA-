# Python Loops
# Python While Loops
i = 1
while i < 5:
    print(i)
    i+=1
    
# The break Statement
# With the break statement we can stop the loop even if the while condition is true:
i = 1
while i < 6:
    print(i)
    if i == 3:
        break    
    i+=1
    
# The continue Statement
# With the continue statement we can stop the current iteration, and continue with the next
i = 0
while i < 6:
    i+=1
    if i == 3:
        continue
    print(i)

## Python For Loops
fruits = ["apple", "banana", "cherry"]
for x in fruits:
    print(x)
    
for x in "banana":
  print(x)
  
fruits = ["apple", "banana", "cherry"]
for x in fruits:
    print(x)
    if x == "banana":
        break

fruits = ["apple", "banana", "cherry"]
for x in fruits:
    if x == "banana":
        break
    print(x)

# The continue Statement
# With the continue statement we can stop the current iteration of the loop, and continue with the next
fruits = ["apple", "banana", "cherry"]
for x in fruits:
    if x == "banana":
        continue
    print(x)

# The range() Function
for i in range(6):
    print(x)
    
for x in range(6):    
    if x == 3: break
    print(x)
else:
    print("Finally finished!")
    

## Nested loop is a loop inside another loop
adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for x in adj:
    for y in fruits:
        print(x,y)
    
    