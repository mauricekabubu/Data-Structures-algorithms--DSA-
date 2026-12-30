## Python __call__() Method
# The __call__() method lets an object be called like a function, using object() syntax.
class ClickCounter:
    def __init__(self):
        self.clicks = 0
        
    def __call__(self):
        self.clicks +=1
        return self.clicks
    
button_clicks = ClickCounter()

print(button_clicks())
print(button_clicks())
print(button_clicks())

