list.remove(element)
print("Before remove:", L) # [2, 3, 6, 8, 2, 9, 2, 3]
L.remove(9)
print("After remove(9):", L) # [2, 3, 6, 8, 2, 2, 3]
# L.remove(100) # This would cause: ValueError: list.remove(x): x not in list
numbers = [1, 2, 3, 2, 4]
numbers.remove(2)
print(numbers) # Output: [1, 3, 2, 4]