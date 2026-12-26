def multiply(number):
    return number * 2

numbers = [2,4,8,16]
for i in numbers:
    print(f"{i} * 2 = {multiply(i)}")

print("=" * 20)

def print_texts(*texts):
    for text in texts:
        print(text, end=" ")

print_texts("Hola", "Mundo", "en", "Python")
