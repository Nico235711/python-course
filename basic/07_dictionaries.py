dictionary = {"nico": 28, "ani": 35, "mica": 31}
print (f"Valor asociado a la clave [nico]: {dictionary['nico']}")
print (f"Valor asociado a la clave [ani]: {dictionary['ani']}")
print (f"Valor asociado a la clave [mica]: {dictionary['mica']}")

print (f"Valor asociado si existe: {dictionary.get('mandy', 'La clave [mandy] no existe en el diccionario')}")
