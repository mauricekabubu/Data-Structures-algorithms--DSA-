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

print("\n")
## Python File Write
# Write to an Existing File
# To write to an existing file, you must add a parameter to the open() function:
# "a" - Append - will append to the end of the file
# "w" - Write - will overwrite any existing content
# Open the file "demofile.txt" and append content to the file:
with open("demofile.txt","a") as f:
    f.write("Now the file has more content.")

# open and read file after the appending:
with open("demofile.txt") as f:
    print(f.read())

print("\n")
# Overwrite Existing Content
# To overwrite the existing content to the file, use the w parameter:
# Open the file "demofile.txt" and overwrite the content
with open("demofile.txt","w") as f:
    f.write("Woops! i have deleted the content.")
    
# open and read the file after overwriting
with open("demofile.txt") as f:
    print(f.read())

print("\n")

# Create a new file called "myfile.txt":
try:
    f = open("myfile.txt", "x")
    print("file has been created!")
except FileExistsError as fe:
    print(f"{str(fe)}")
    
print("\n")
    
## Python Delete File
# To delete a file, you must import the OS module, and run its os.remove() function:
# Remove the file "demofile.txt":
import os
os.remove("myfile.txt")

# Check if File exist:
# To avoid getting an error, you might want to check if the file exists before you try to delete it:
# Check if file exists, then delete it:
import os
if os.path.exists("myfile.txt"):
    os.remove("myfile.txt")
else:
    print("The file does not exist")

print("\n")  

# Delete Folder
# To delete an entire folder, use the os.rmdir() method:
# Remove the folder "myfolder":
import os
try:
    os.rmdir("myfolder")
    raise PermissionError 
except FileNotFoundError as f:
    print(f"{str(f)}")
    
    
   
