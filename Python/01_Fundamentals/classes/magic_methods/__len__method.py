# The __len__() Method
# The __len__() method controls what the built-in len() function returns for your object.
class Company:
    def __init__(self, employees):
        self.employees = employees
        
    def __len__(self):
        return len(self.employees)

c1 = Company(["Wanjiru","Ann","Kamau","Juma","Kibet"])
print(len(c1))
