def multiply(number):
    return number * 2

def module_introduction():
    print("Estamos en la introducción a los módulos en Python")

def main():
    numbers = [2,4,8,16]
    for i in numbers:
        print(f"{i} * 2 = {multiply(i)}")