### SyntaxError ###

# print "Hola mundo"
print ("Hola mundo")

### TypeError ###

# print(2 + "2")
print(2 + 2)

### NameError ###

name = "Nova"
# print(nme)
print(name)

### IndentationError ###

numbers = [1,2,3,4,5]
for i in numbers:
    print(i, end=" ")
print()

### IndexError ###

# print(numbers[5])

### ModuleNotFoundError ###

# import maths

### AttributeError ###

import math

# print(math.PI)

### KeyError ###

dictionary = { "messi": 10 }
# print(dictionary["messis"])
print(dictionary["messi"])