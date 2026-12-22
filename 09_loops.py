# no incluye el 10 en el loop
number = 10
for i in range(number):
    print(f"i = {i}")
print("=" * 20)

# incluye el 35 en el loop
number = 35
print("\n=== BIENVENIDO AL FIZZ-BUZZ ===")
for i in range(1, number + 1):
    if (i % 3 == 0 and i % 5 == 0):
        print("FIZZBUZZ")
    elif (i % 3 == 0):
        print("FIZZ")
    elif (i % 5 == 0):
        print("BUZZ")
print("=" * 20)

iterator = 0
print("Explorando el while loop")
while (iterator < 10):
    print(iterator, end=" ")
    iterator += 1

iterator = 0
print("\nRompiendo el while loop")
while (iterator < 10):
    if (iterator == 5): 
        print(f"El valor final de iterator es {iterator}")
        break
    iterator += 1

my_dict = {"apples": 3, "oranges": 5, "bananas": 10}
for key, value in my_dict.items():
    print(f"La key '{key}' esta asociada al valor '{value}'")