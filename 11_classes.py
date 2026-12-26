class Person:
    def __init__(self, name, last_name): 
        self.__name = name
        self.__last_name = last_name

    def walk(self):
        return f"{self.get_full_name()} esta caminando"

    def set_name(self, name):
        self.__name = name

    def set_last_name(self, last_name):
        self.__last_name = last_name

    def get_full_name(self):
        return f"{self.__name} {self.__last_name}"

person = Person("Nico", "Mondongo")
# print(person.__full_name)
print(person.walk())
print("Cambiando nombre y apellido...")
person.set_name("Nova")
person.set_last_name("Danvers")
print(person.walk())