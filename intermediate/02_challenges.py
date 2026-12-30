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

print("=========== ¿Es un anagrama? ===========")

def is_anagram(str1, str2):
    s1 = str1.lower()
    s2 = str2.lower()
    if (s1 == s2): return False
    return sorted(s1) == sorted(s2)

result = is_anagram("roma", "ROMA")
print(f"El resultado es: {result}")
result = is_anagram("roma", "amor")
print(f"El resultado es: {result}")
