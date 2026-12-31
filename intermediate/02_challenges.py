"""
Escribe un programa que muestre por consola (con un print) los
números de 1 a 100 (ambos incluidos y con un salto de línea entre
cada impresión), sustituyendo los siguientes:
- Múltiplos de 3 por la palabra "fizz".
- Múltiplos de 5 por la palabra "buzz".
- Múltiplos de 3 y de 5 a la vez por la palabra "fizzbuzz".
"""

# print("=========== FIZZBUZZ ===========")

# def fizzbuzz(n):
#     if  (n % 3 == 0 and n % 5 == 0):
#         print("fizzbuzz")
#     elif  (n % 3 == 0):
#         print("fizz")
#     elif  (n % 5 == 0):
#         print("buzz")
#     else:
#         print(n)

# my_range = range(1, 100 + 1)
# for i in my_range:
#     fizzbuzz(i)
# print("==============================")

"""
Escribe una función que reciba dos palabras (String) y retorne
verdadero o falso (Bool) según sean o no anagramas.
- Un Anagrama consiste en formar una palabra reordenando TODAS las letras de otra palabra inicial.
- NO hace falta comprobar que ambas palabras existan.
- Dos palabras exactamente iguales no son anagrama.
"""

# print("=========== ¿Es un anagrama? ===========")

# def is_anagram(str1, str2):
#     s1 = str1.lower()
#     s2 = str2.lower()
#     if (s1 == s2): return False
#     return sorted(s1) == sorted(s2)

# result = is_anagram("roma", "ROMA")
# print(f"El resultado es: {result}")
# result = is_anagram("roma", "amor")
# print(f"El resultado es: {result}")
# print("==============================")

"""
Escribe un programa que imprima los 50 primeros números de la sucesión
de Fibonacci empezando en 0.
- La serie Fibonacci se compone por una sucesión de números en
la que el siguiente siempre es la suma de los dos anteriores.
0, 1, 1, 2, 3, 5, 8, 13...
"""

# print("=========== La sucesión de fibonacci ===========")

# def fibonacci():
#     fibonacci_list = [0, 1]
#     first_member = 0
#     second_member = 1
#     print(first_member, second_member, end=", ")
#     for i in range(2, 50):
#         fibonacci_list.append(fibonacci_list[i - 1] + fibonacci_list[i - 2])
#         sum = first_member + second_member
#         first_member = second_member
#         second_member = sum
#         print(sum, end=", ")
#     print(fibonacci_list)

# fibonacci()
# print("==============================")

"""
Escribe un programa que se encargue de comprobar si un número es o no primo.
Hecho esto, imprime los números primos entre 1 y 100.
"""

# print("=========== ¿Es un número? ===========")

# def is_prime(number):
#     if (number <= 1): return
#     divisor = 2
#     for i in range(2, number):
#         if (number % i == 0):
#             divisor += 1
#     return True if divisor == 2 else False

# for i in range(1, 101):
#     print(f"{i} es un número primo? {is_prime(i)}")
# print("==============================")

"""
Crea un programa que invierta el orden de una cadena de texto
sin usar funciones propias del lenguaje que lo hagan de forma automática.
- Si le pasamos "Hola mundo" nos retornaría "odnum aloH"
"""

print("=========== Invirtiendo cadenas ===========")

def reverse_str(str):
    # return "".join(reversed(str))
    reversed_str = ""
    for letter in str:
        reversed_str = letter + reversed_str
    return reversed_str

str = input("Ingrese la cadena de caracteres que quieres revertir: ")
result = reverse_str(str)
print(f"{str} al reves es: {result}")
print("==============================")
