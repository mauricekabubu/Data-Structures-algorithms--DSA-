# We create a calculor program using classes to learn about importing modules to other modules
import math

class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    
    def add(self):
        return self.a + self.b
    
    def sub(self):
        return self.a - self.b
    
    def mul(self):
        return self.a * self.b
    
    def div(self):
        return self.a / self.b
    
    def pow(self):
        return self.a ** self.b
    
    def mod(self):
        return self.a % self.b

    def absvalue(self):
        result = (self.a * self.b)/ 999
        return abs(result)
    
    def floorValue(self):
        result = self.a / self.b
        return math.floor(result)
    
    def ceilValue(self):
        result =  self.a / self.b
        return math.ceil(result)
    
    def sqrtValue(self):
        result = self.a * self.b
        
        return math.sqrt(result)
    
    
