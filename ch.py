# Question 1: Multiply all items in a list

numbers = [2, 3, 6]
result = 1

for number in numbers:
    result *= number

print(result)  # 36

# Question 2: Sort tuples by their last element

items = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]

items.sort(key=lambda item: item[-1])

print(items)

# Question 3: Combine two dictionaries and add common values

d1 = {"a": 100, "b": 200, "c": 300}
d2 = {"a": 300, "b": 200, "d": 400}

result = d1.copy()

for key, value in d2.items():
    if key in result:
        result[key] += value
    else:
        result[key] = value

print(result)
# {'a': 400, 'b': 400, 'c': 300, 'd': 400}

# Question 4: Create a dictionary of numbers and their squares

n = int(input("Enter a number: "))

squares = {}

for i in range(1, n + 1):
    squares[i] = i * i

print(squares)

# Question 5: Sort tuples by their float element

items = [
    ("item1", "12.20"),
    ("item2", "15.10"),
    ("item3", "24.5")
]

items.sort(key=lambda item: float(item[1]), reverse=True)

print(items)

# Question 6: Sets

# Create a set
numbers = {0, 1, 2, 3, 4}
print(numbers)

# Iterate over the set
for number in numbers:
    print(number)

# Add members
numbers.add(5)
numbers.update({6, 7})
print(numbers)

# Remove members
numbers.remove(2)   # Error if 2 does not exist
numbers.discard(3)  # No error if 3 does not exist

print(numbers)
