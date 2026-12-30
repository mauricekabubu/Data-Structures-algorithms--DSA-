# Python __contains__() Method
class Company:
    def __init__(self, employees):
        self.employees = employees
    
    def __contains__(self, name):
        return name in self.employees
    
c1 = Company(["Emmah","Bill","Kosgei","Otieno"])
print("Emmah" in c1)

