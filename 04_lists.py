list = [1,2,3,4,5]
list.append(6)
print (f"list.append(6): {list}")
list.remove(4)
print (f"list.remove(4): {list}")
list.sort(reverse=True)
print (f"list.sort(): {list}")
print (f"list[2]: {list[2]}")
list.clear()
print (f"list.clear(): {list}")
list2 = [1,"hola"]
print (list2)