# This module is for testing a pip package code in pip.txt under package installation
import camelcase

c = camelcase.CamelCase()

txt = "hello world"

# This method capitalizes the first letter of each word.
print(c.hump(txt)) # expected results: Hello World


