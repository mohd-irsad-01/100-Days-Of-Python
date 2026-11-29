# 1. Numbers and their squares
squares = {x: x ** 2 for x in range(1, 6)}
print("Squares:", squares)

# 2. Numbers and their cubes
cubes = {x: x ** 3 for x in range(1, 6)}
print("Cubes:", cubes)

# 3. Even numbers dictionary
even_numbers = {x: x for x in range(1, 11) if x % 2 == 0}
print("Even Numbers:", even_numbers)

# 4. Names into uppercase
names = ["irsad", "rahul", "amit"]
upper_names = {name: name.upper() for name in names}
print("Uppercase Name:", upper_names)
