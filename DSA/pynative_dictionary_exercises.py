"""
1. Problem Statement: Write a Python program to add a new key-value pair to a dictionary,
 modify an existing value, and access a specific key.
"""

student = {"name": "Alice", "age": 20, "grade": "B"}
# O/P - {"name": "Alice", "age": 21, "grade": "B", "city": "New York"}

student["age"] = 21
student["city"] = "New York"

print(student)


"""
2. Problem Statement: Write a Python program to remove a specific key from a dictionary, 
retrieve all key-value pairs, and check whether a given key exists.
"""
car = {"brand": "Toyota", "model": "Camry", "year": 2022, "color": "blue"}

# del car["color"]

car.pop('color')
print(car)

print(car.items())

print("brand exist: ", "brand" in car)
print("color exist: ", "color" in car)



"""
3. Problem Statement: Write a Python program to create a dictionary by mapping two equal-length lists, 
one containing keys and the other containing values.
"""

keys = ["name", "age", "city"]
values = ["Bob", 25, "London"]

my_dict = dict(zip(keys, values))

print(my_dict)

my_new_dict = {}
for i in range(0, len(keys)):
    my_new_dict[keys[i]] = values[i]

print(my_new_dict)

# 4. Clear dictionary
"""
Problem Statement: Write a Python program to remove all items from a dictionary 
while keeping the dictionary object itself intact.
"""

inventory = {"apples": 10, "bananas": 5, "oranges": 8}

inventory.clear()

print(inventory)