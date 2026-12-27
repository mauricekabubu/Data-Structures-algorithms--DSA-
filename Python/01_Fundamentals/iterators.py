## Python Iterators
# Iterator vs Iterable
mytuple = ("banana","apple","mango")
myit = iter(mytuple)

print(next(myit))
print(next(myit))
print(next(myit))

# Strings are also iterable objects, containing a sequence of characters:
mystr = "banana"
myit = iter(mystr)

print(next(myit))
print(next(myit))
print(next(myit))
print(next(myit))
print(next(myit))
print(next(myit))

# Looping Through an Iterator
mytuple = ("apple","mango","orange","melon")
for x in mytuple:
    print(x)
    
# Iterate the characters of a string:
mystr = "Banana"
for x in mystr:
    print(x)

## Create an Iterator
class MyNumbers:
    def __iter__(self):
        self.a = 1
        return self 
    
    def __next__(self):
        x = self.a
        self.a +=1
        return x
    
myclass = MyNumbers()
myiter = iter(myclass)

print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))

# StopIteration
class MyNumbers:
    def __iter__(self):
        self.a = 1
        return self
    
    def __next__(self):
        if self.a <= 20:
            x = self.a
            self.a +=1
            return x
        else:
            raise StopIteration

myclass = MyNumbers()
myiter = iter(myclass)

for x in myiter:
    print(x)
    
            
