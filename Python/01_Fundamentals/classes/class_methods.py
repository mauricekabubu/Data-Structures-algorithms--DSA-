## Class Methods
# create a class method
class Car:
    def __init__(self,name,brand):
        self.name = name
        self.brand = brand
        
c1 = Car("MarkX","Toyota")
print(c1.name)
print(c1.brand)

# Methods with Parameters
class Calculator:
    def add(self,a,b):
        return a+b
    
    def mutiply(self,a,b):
        return a*b
    
    def divide(self, a, b):
        return a/b
    
c1 = Calculator()
print(c1.add(56,45))
print(c1.mutiply(7,8))
print(c1.divide(10,5))


# Methods Accessing Properties
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def get_info(self):
        print(f"Hello, my name is {self.name} and am {self.age} years old")
    
p1 = Person("Ashley",4)
p1.get_info()


# Methods Modifying Properties
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def happy_birthday(self):
        self.age +=1
        print(f"Happy birthday {self.name}, you are now {self.age} years old.")
        
p1 = Person("Ashley",3)
p1.happy_birthday()

## The __str__() Method
# The __str__() method is a special method that controls what is returned when the object is printed
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return f"{self.name} {self.age}"
    
p1 = Person("Tim", 26)
print(p1)

## Multiple Methods
# A class can have multiple methods that work together

class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []
    
    def add_song(self, song):
        self.songs.append(song)
        print(f"Added: {song}")
        
    def remove_song(self, song):
        if song in self.songs:
            self.songs.remove(song)
            print(f"Removed: {song}")
    def show_songs(self):
        print(f"Playlist {self.name}: ")
        for song in self.songs:
            print(f"- {song}")
            
my_playlist = Playlist("Favourites")
my_playlist.add_song("Candy Shop")
my_playlist.add_song("Daylight")
my_playlist.add_song("me and the devil")
my_playlist.show_songs()

# Delete Methods
class Person:
    def __init__(self, name):
        self.name = name
        
    def greet(self):
        print(f"Hello, {self.name}")
    
p1 = Person("Ash")
p1.greet()

del Person.greet
try:    
    p1.greet()
except AttributeError as e:
    print(f"{str(e)}")
    