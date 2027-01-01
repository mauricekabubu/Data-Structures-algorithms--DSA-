# Python String Formatting
# F-Strings
# Create an f-string
txt = f"The price is 49 dollars"
print(txt)

# Placeholders and Modifiers
# Add a plcaholder for the price variable
price = 49
txt = f"The price is {price} dollars"
print(txt)

# A placeholder can also include a modifier to format the value.
# A modifier is included by adding a colon : followed by a legal formatting type, like .2f which means fixed point number with 2 decimals:
# Display the price with 2 decimals:
price = 50
txt = f"The price is {price:.2f} dollars"
print(txt)

# Display the value 95 with 2 decimals:
txt = f"The price of a Phone Folder is {95:.2f} dollars"
print(txt)

# Perform Operations in F-Strings
# Perform a math operation in the placeholder, and return the result:
txt = f"The price of a Phone Casing is {59*3:.2f} dollars"
print(txt)

# You can perform math operations on variables:
# Add taxes before displaying the price:
price = 49
tax = 0.25
txt = f"The price is {price + (price*tax):.2f} dollars"
print(txt)

# You can perform if...else statements inside the placeholders:
# Return "Expensive" if price is over 50, otherwise return "Cheap"
price = 49
txt = f"The price is {'Expensive' if price > 50 else 'cheap'}"
print(txt)

# Execute Functions in F-Strings
# You can execute a function inside the placeholder, and return the result:
# Use the string method Upper() to convert a value to upper case:
fruit = "apple"
txt = f"The fruit is {fruit.upper()}"
print(txt)

# Create a function that converts feet into meters
def converter(x):
    return x * 0.3048

# Execute the function inside the placeholder, and return the result:
txt = f"a plane is flying at {converter(10000)} meters"
print(txt)

# More Modifiers
# Use a comma as a thousand separator:
price = 95000
txt = f"The price is {price:,} dollars"
print(txt)

# String format()
# Use the format() method to format a string:
# Add a placeholder where you want to display the price:
price = 49
txt = "The price is {} dollars"
# You can add a placeholder by using curly brackets {}. The format() method takes the arguments and formats them into the string:
txtx = "The price is {:.2f} dollars"
print(txt.format(price))
print(txtx.format(price))

# Mutiple values
quantity = 3
itemno = 2
price = 59
txt = "I want {} pieces of item number {} for {:.2f} dollars."
print(txt.format(quantity, itemno, price))

# Index Numbers
# You can use index numbers (a number inside the curly brackets {0}) to be sure the values are placed in the correct placeholders:
quantity = 230
itemno = 657
price = 103
myorder = "I want {0} pieces of item number {1} for {2:.2f} dollars."
print(myorder.format(quantity, itemno, price))

# Also, if you want to refer to the same value more than once, use the index number:
age = 23
name = "John"
city = "Nairobi"
occupation = "Developer"
txt = "My name is {1}. I am {0} years old. I live in {2}. I work as a {3} in {2} in a NGO organization."
print(txt.format(age, name, city, occupation))

# Named Indexes
txt = "I have a {carname}, it is a {model} from {year}."
print(txt.format(carname = "BMW", model="M series", year=2020))

# End of PYTHON STRING FORMATTING
