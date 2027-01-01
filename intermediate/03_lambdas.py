sum_two_numbers = lambda number1, number2: number1 + number2

def sum(number1, number2):
    return sum_two_numbers(number1, number2)

def sum_and_lambda(function_value):
    return 10 + function_value

number1 = 10
number2 = 10
result = sum(number1, number2)
print(f"{number1} + {number2} = {result}")
result = sum_and_lambda(sum_two_numbers(10, 10))
print(f"El resultado es: {result}")
