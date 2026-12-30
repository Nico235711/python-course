def multiply(n):
    return n * 2

list = [x for x in range(8)]
list_comprehension_2 = [multiply(x) for x in list]
even_list_comprehension = [x for x in list if x % 2 == 0]
str_list = ["Hola" for x in list]
print(f"Mi lista original: {list}")
print(f"Mi lista por comprensión con sus valor duplicados es: {list_comprehension_2}")
print(f"Mi lista por comprensión solo de pares es: {even_list_comprehension}")
print(f"Mi lista por comprensión de strings es: {str_list}")
