list = [1,2,3,4,5,6,7,8,9,10]
list_comprehension = [x for x in list]
list_comprehension_2 = [x * 2 for x in list]
even_list_comprehension = [x for x in list if x % 2 == 0]
print(f"Mi lista original: {list}")
print(f"Mi lista por comprensión es: {list_comprehension}")
print(f"Mi otra lista por comprensión es: {list_comprehension_2}")
print(f"Mi lista por comprensión solo de pares es: {even_list_comprehension}")