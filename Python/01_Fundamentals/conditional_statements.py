# Python Conditions and If, elif and else statements

# if statements
a = 20
b = 450

if b > a:
    print(f"{b} is greater than {a}")
    
# Checking if a number is positive
number = 5
if number > 0:
    print(f"{number} is a positive number.")
    
# Multiple Statements in If Block
# You can have multiple statements inside an if block. All statements must be indented at the same level.
age = 20

if age>=18:
    print("You are an adult")
    print("You are eligible to vote")
    print("You have full legal rights")
    
# Using Variables in Conditions
# Boolean variables can be used directly in if statements without comparison operators.
is_logged_in = True
if is_logged_in:
    print("Welcome back")
    
## Python Elif Statement
a = 34
b =34

if b > a:
    print(f"{b} is greater than {a}")
    
elif a == b:
    print(f"{a} is equal to {b}")
    
# Multiple Elif Statements
# You can have as many elif statements as you need. Python will check each condition in order and execute the first one that is true.
score = 75

if score>=90:
    print("Grade: A")

elif score>=80:
    print("Grade: B")

elif score>=70:
    print("Grade: C")
    
elif score>=60:
    print("Grade: D")

elif score>=50:
    print("Grade: E")

# How Elif Works
age = 25

if age < 13:
    print("You are a child")

elif age < 20:
    print("You are a teenager")

elif age < 65:
    print("You are an adult")
    
elif age >= 65:
    print("You are a senior")
    
# When to Use Elif
# Use elif when you have multiple mutually exclusive conditions to check. This is more efficient than using multiple separate if statements because Python stops checking once it finds a true condition.
day = 3

if day == 1:
    print("Monday")

elif day == 2:
    print("Tuesday")

elif day == 3:
    print("Wednesday")

elif day == 4:
    print("Thursday")
    
elif day == 5:
    print("Friday")
    
elif day == 6:
    print("Saturday")
    
elif day == 7:
    print("Sunday")

# Python Else Statement
# The Else Keyword
# The else keyword catches anything which isn't caught by the preceding conditions.

# The else statement is executed when the if condition (and any elif conditions) evaluate to False.
a = 200
b = 33

if b > a:
    print("b is greater than a")
    
elif b == a:
    print("b is equal to a")

else:
    print("a is greater than b")

# Else Without Elif
# You can also have an else without the elif:
a = 260
b = 34

if b > a:
    print("b is greater than a")
    
else:
    print("a is greater than b")

# How Else Works
# Checking even or odd numbers
number = 7

if number % 2 == 0:
    print("number is even")

else:
    print("number is odd")

# Complete If-Elif-Else Chain
# You can combine if, elif, and else to create a comprehensive decision-making structure.
# Temperature classifier:
temperature = 22 

if temperature > 30:
    print("It's hot outside!")

elif temperature > 20:
    print("It's warm outside!")

elif temperature > 10:
    print("It's cool outside!")
    
else:
    print("It's cold outside!")

# Else as Fallback
# The else statement acts as a fallback that executes when none of the preceding conditions are true. This makes it useful for error handling, validation, and providing default values.
username = "Emil"

if len(username) > 0:
    print(f"Welcome back {username}")

else:
    print("error occurred!")

# Python Shorthand If
# Short Hand If
# If you have only one statement to execute, you can put it on the same line as the if statement.
a = 7
b = 2
if a > b: print("a is greater than b")

# Short Hand If ... Else
# If you have one statement for if and one for else, you can put them on the same line using a conditional expression:
a = 2
b = 858
print("A") if a > b else print("B")

# Assign a Value With If ... Else
# You can also use a one-line if/else to choose a value and assign it to a variable:
a = 10
b = 98

bigger = a if a > b else b
print(f"Bigger: {bigger}")

# Multiple Conditions on One Line
# You can chain conditional expressions, but keep it short so it stays readable:
a = 330
b = 330
print("A") if a > b else print("=") if a == b else print("B")

# Finding the maximum of two numbers:
a = 7
b = 8

max_value = a if a > b else b
print(f"Maximum value: {max_value}")

# Setting a default value:
username = ""
display_name = username if username else "Guest"

print(f"Welcome, {display_name}")
