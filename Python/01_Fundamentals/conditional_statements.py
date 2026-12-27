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

## The and Operator
# Test if a is greater than b, AND if c is greater than a:
a = 200
b = 45
c = 300

if a > b and c > a:
    print("Both conditionals are True")
    
## The or Operator
# Test if a is greater than b, OR if a is greater than c
a = 200
b = 45
c = 800

if a > b or a > c:
    print("At least one of the conditions is true")
    

## The not Operator
# Test if a is NOT greater than b:
a = 20
b = 680
if not a > b:
    print("a is not greater than b")
    
## Combining Multiple Operators
# Combining and, or, and not:
age = 25
is_student = False
has_discount_code = True

if (age < 18 or age > 65) and not is_student or has_discount_code:
    print("Discount applies")
    
  

# Truth Tables
# Understanding how logical operators work with different values:

# and Operator Truth Table
# Condition 1	Condition 2	Result
# True	True	True
# True	False	False
# False	True	False
# False	False	False
# or Operator Truth Table
# Condition 1	Condition 2	Result
# True	True	True
# True	False	True
# False	True	True
# False	False	False


# Using Parentheses for Clarity
# Using parentheses for complex conditions:
temperature = 25
is_raining = False
is_weekend = True   

if (temperature > 20 and not is_raining) or is_weekend:
    print("Great day for outdoor activities")
    
# User authentication check:
username = "Sammy"
password = "Secret123"
is_verified = True

if username and password and is_verified:
    print("Login successful")
else:
    print("Login failed")
    
# Range checking with logical operators:
score = 76

if score>=0 and score<=100:
    print("Valid score")
else:
    print("Invalid score")
    
# Python Nested If
# Nested If Statements
x = 41

if x > 10:
    print("Above ten, ")
    if x > 20:
        print("and also above 20")
    else:
        print("but not above 20")

# How Nested If Works
# Checking multiple conditions with nesting:
age = 20
has_license = True

if age >= 18:
    if has_license:
        print("You can drive")
    
    else:
        print("You need a license!")
    
else:
    print("You are too young to drive!")
    
# Multiple Levels of Nesting
# Three levels of nesting:
score = 89
attendance = 90
submitted = True

if score >= 60:
    if attendance >= 80:
        if submitted:
            print("Pass with good standing")
        else:
            print("Pass but missing assignment!")
    else:
        print("Pass but low attendance!")
else:
    print("Fail")
    

# Nested If vs Logical Operators
temperature = 25
is_sunny = True

if temperature > 20:
    if is_sunny:
        print("Perfect beach weather!")

# Could also be written with and
temperature = 26
is_sunny = True

if temperature > 20 and is_sunny:
    print("Perfect beach weather!")
    
# Login validation with nested checks:
username = "Mark"
password = "Python123"
is_active = True

if username:
    if password:
        if is_active:
            print("Login successful")
        else:
            print("Account is not active!")
    else:
        print("password is required!")
    
else:
    print("Username is required!")
    
# Grade calculation with nested logic:
score = 85
extra_credit = 5

if score >= 90:
    if extra_credit > 0:
        print("A+ grade")
    else:
        print("A grade")

elif score >= 80:
    print("B grade")

else:
    print("C grade or below!")

# Python Pass Statement
# The pass statement
a = 33
b = 200

if b > a:
    pass

# Placeholder for future implementation:
age = 20

if age < 18:
    pass # TODO: Add underage logic later

else:
    print("Access granted!")
    

# pass with Multiple Conditions
value = 50

if value < 0:
    print("Negative value")

elif value == 0:
    pass # Zero case - no action needed

else:
    print("Positive value")
    
# pass in Other Contexts
# pass using functions
def calculate_discount(price):
    pass # TODO: Implement discount logic

# Function exists but doesn't do anything yet

