def sum_one(value):
    return value + 1

def multiply(value):
    return value * 5

def sum_two_values_and_one(function):
    return function(10 + 10)

# result = sum_two_values_and_one(sum_one)
# print(f"El resultado es: {result}")
# result = sum_two_values_and_one(multiply)
# print(f"El resultado es: {result}")

### Closures ###

def sum_ten():
    def add(value):
        return value + 10
    return add(10)

print(f"10 + 10 = {sum_ten()}")

### Built-in Higher Function ###

numbers = [1, 2, 3, 4, 5]

### Map ###

result = list(map(lambda number: number * 2, numbers))
print(f"El resultado es: {result}")

### Filter ###

result = list(filter(lambda number: number % 2 == 0, numbers))
print(f"El resultado es: {result}")

### Reduce ###
from functools import reduce

def multiply(accumulator, number):
    return accumulator + number

print(f"El resultado del reduce es: {reduce(multiply, numbers)}")