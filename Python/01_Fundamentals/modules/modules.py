# import and use the calculator module
from calculator import Calculator

c = Calculator(40, 5)

print(f"The sum of {c.a} + {c.b} = {c.add()}")
print(f"The subtraction of {c.a} - {c.b} = {c.sub()}")
print(f"The multiplication of {c.a} x {c.b} = {c.mul()}")
print(f"The Division of {c.a} / {c.b} = {c.div()}")
print(f"The modulus of {c.a} % {c.b} = {c.mod()}")
print(f"The power of {c.a} ** {c.b} = {c.pow()}")
print(f"The squareroot of {c.a} & {c.b} = {c.sqrtValue()}")
print(f"The floor of {c.a} / {c.b} = {c.floorValue()}")
print(f"The ceil of {c.a} / {c.b} = {c.ceilValue()}")
print(f"The Absolute Positive value of {c.a} & {c.b} = {c.absvalue()}")




