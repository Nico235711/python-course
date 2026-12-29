def divide(n1, n2):
    try:
        print("Bloque try. Se puede realizar la operación?")
        print(f"{n1} / {n2} = {n1 / n2}")
    except:
        print("Bloque except. No se puede realizar la operación, revisa tu implementación")
    else:
        print("Bloque else")
    finally:
        print("Esto de aca siempre se ejecuta porque esta dentro de un bloque finally")


# divide(5,2)
# print("=" * 100)
# divide(5,0)

def print_exceptions(n1, n2):
    try:
        print(f"{n1} / {n2} = {n1 / n2}")
    except TypeError:
        print("Tienes un error de tipo. Revisa tu implementación")
    except ZeroDivisionError:
        print("No se puede dividir por 0. Revisa tu implementación")

print_exceptions(1,'1')
print_exceptions(1,0)