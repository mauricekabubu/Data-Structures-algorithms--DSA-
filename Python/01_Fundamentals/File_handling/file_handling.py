## Python File Handling
# To open a file for reading it is enough to specify the name of the file:
f = open("file_handling.txt", "rt")
print(f)

print("\n")
# Python File Open
# Reading python files
x = open("demofile.txt")
print(x.read())

print("\n")
# Open a file on a different location:
try:
    f = open("D:\\myfiles\welcome.txt")
    print(f.read())
except FileNotFoundError as f:
    print(f"{str(f)}")

print("\n")
# Using the with statement
# You can also use the with statement when opening a file:
# Using the with keyword:
with open("file_handling.txt") as f:
    print(f.read())

# Close Files
# Close the file when you are finished with it:
f = open("demofile.txt")
print(f.readline())
f.close()

# Read Only Parts of the File
# Return the 5 first characters of the file:
with open("demofile.txt") as f:
    print(f.read(5))
    
print("\n")
# Read Lines
# Read one line of the file:
with open("file_handling.txt") as f:
    print(f.readline())

# Read two lines of the file:
with open("demofile.txt") as f:
    print(f.readline())
    print(f.readline())
    
# By looping through the lines of the file, you can read the whole file, line by line:
# Loop through the file line by line:
with open("demofile.txt") as f:
    for x in f:
        print(x)
        