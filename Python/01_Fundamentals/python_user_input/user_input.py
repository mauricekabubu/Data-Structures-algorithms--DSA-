# Python User Input
# User Input
# Ask for user input
print("Enter your name")
name = input()
print(f"Hello {name}")

# Using prompt
# Add a message infront of the user input:
name = input("Enter your name:")
print(f"Hello {name}")

# Multiple Inputs
name = input("Enter your name: \n")
print(f"Hello {name}")
fav1 = input("What's your favourite animal? \n")
fav2 = input("What's your favourite colour? \n")
fav3 = input("What's your favourite number? \n")
print(f"Do you want a {fav2} {fav1} with {fav3} legs?")


# Input Number
# To find the squareroot, the input has to be converted to a number:
import math

x = input("Enter a number: \n")
# Find the squareroot of the number 
y = math.sqrt(float(x))
print(f"The squareroot of {x} is {y}")


# Validate Input
# Keep asking until you get a valid number:
y = True
while y == True:
    x = input("Enter a number: \n")
    try:
        x = float(x)
        y = False
    except:
        print("Wrong input, please try again!")
        
print("Thank you for entering a valid number!")

    
