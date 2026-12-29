# import my_functions_module
from basic.my_functions_module import *

print("Usando módulos creados por el usuario")
module_introduction()
numbers = [2,4,8,16]
print("La función 'multiply' se llama desde otro archivo Python")
for i in numbers:
    print(f"{i} * 2 = {multiply(i)}")

print("=" * 100)

import math
import random

print("Usando módulos nativos")
print(f"Nro. PI usando la librería 'math': {math.pi}")
print(f"Nro. random usando la librería 'random': {random.random()}")